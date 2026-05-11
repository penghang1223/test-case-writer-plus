### MySQL 死锁分析与解决方案

在 MySQL 中，死锁是指两个或多个事务相互等待对方释放锁，从而导致它们无法继续执行。通常，MySQL 会自动检测到死锁并回滚其中一个事务，以便其他事务能够继续执行。

#### 一、死锁的定义

死锁发生在多个事务相互持有锁并且等待对方释放锁的情况下。具体来说，当事务 A 持有锁 L1 并等待锁 L2，而事务 B 持有锁 L2 并等待锁 L1 时，这就形成了一个死锁。 MySQL 会检测到死锁并回滚其中一个事务，以解开死锁。

死锁的发生需要满足以下四个必要条件：

- 互斥条件 (Mutual Exclusion) ：
- 事务必须至少持有一个资源的排他性锁，且该资源只能被一个事务持有。
- 例如，事务 A 持有对某一行的排他锁（ X 锁），其他事务无法获得该行的锁，直到事务 A 释放该锁。
- 持有并等待条件 (Hold and Wait) ：
- 事务至少持有一个资源的锁，并且正在等待其他事务持有的资源。
- 例如，事务 A 已经持有锁 L1 ，并且正在等待锁 L2 ，而锁 L2 被事务 B 持有。
- 非抢占条件 (No Preemption) ：
- 一旦事务获得锁，其他事务无法强行夺取这个锁。只能等该事务释放资源。
- 例如，事务 A 获得了锁 L1 后，事务 B 不能强行夺回锁 L1 ，只能等待事务 A 自愿释放锁。
- 循环等待条件 (Circular Wait) ：
- 存在一个事务等待链，其中每个事务都持有其他事务正在等待的资源。
- 例如，事务 A 等待事务 B 持有的锁 L2 ，而事务 B 又等待事务 A 持有的锁 L1 。这种情况下，A 等待 B，B 等待 A，形成了一个环状的等待链。
#### 二、死锁发生的常见原因

锁类型

- 行锁(record lock): 请注意它是针对索引的锁（所以如果没有索引时，最终行锁就会导致整个表都会被锁住）
- 共享锁(S Lock): 也叫读锁，共享锁之间不会相互阻塞（顾名思义）
- 排它锁(X Lock): 也叫写锁，排它锁一次只能有一个session（或者说事务？）持有
- 间隙锁(gap lock): 针对索引之间的间隙
- Next-key锁（Next-key lock)：可以简单理解为行锁 + 间隙锁
链接: https://zhuanlan.zhihu.com/p/15093839844
1. 事务顺序问题 ：
- 不同的事务在不同的顺序上获取锁，可能导致死锁。例如，事务 A 获取锁 L1，事务 B 获取锁 L2，然后相互等待对方的锁。
1. 锁粒度不当 ：
- 锁粒度过大或过小都可能导致死锁。过大粒度会增加锁的竞争，过小粒度可能导致多个锁之间的依赖关系过于复杂，增加死锁风险。
1. 长时间持有锁 ：
- 如果事务在执行过程中持有锁的时间过长（例如需要进行复杂的计算或者处理），可能导致其他事务无法获取到所需的锁，从而形成死锁。
1. 不一致的事务设计 ：
- 事务在不同的数据库表上操作，且操作的顺序不同，会增加死锁的概率。
#### 三、如何诊断死锁

1. 查看死锁信息 ：
MySQL 提供了 SHOW ENGINE INNODB STATUS 命令，能够输出最近一次死锁的详细信息。可以通过以下方式查询死锁信息：
SHOW ENGINE INNODB STATUS;
其中， LATEST DETECTED DEADLOCK 部分会显示死锁的详细信息，包括以下内容：
- 死锁发生的时间
- 涉及的事务
- 锁的类型和对象
- 事务的等待情况
- 回滚的事务
![KxHrdgooZoBd.png](images/KxHrdgooZoBd.png)

![DNcrd51TWo6M.png](images/DNcrd51TWo6M.png)

![R4Sbdgep0oG8.png](images/R4Sbdgep0oG8.png)

1. 启用死锁日志
为了在 MySQL 中自动记录死锁日志，可以在配置文件 my.cnf 中启用死锁日志：
然后tail-f 查询数据库日志，死锁日志示例:

![HmS0dGwJPovA.png](images/HmS0dGwJPovA.png)

![Wb2fdvttvoyP.png](images/Wb2fdvttvoyP.png)

1. 
#### 四、解决死锁的方法

1. 优化查询顺序 ：
- 确保所有的事务在相同的顺序上获取锁，避免事务之间形成环状依赖。可以通过对表的操作顺序进行统一来避免死锁的发生。
1. 减小事务粒度 ：
- 尽量避免长时间持有锁。通过减少事务执行的时间，可以减少发生死锁的概率。
1. 使用适当的事务隔离级别 ：
- 使用较低的事务隔离级别，如 READ COMMITTED 或 READ UNCOMMITTED ，可能会减少锁的竞争，但也可能导致脏读等问题。
- REPEATABLE READ 或 SERIALIZABLE 隔离级别虽然能保证数据一致性，但在高并发下可能导致更多的锁竞争，需谨慎使用。
1. 增加索引优化查询 ：
- 通过增加合适的索引，可以加速查询并减少锁定的数据范围，从而降低发生死锁的风险。
1. 使用死锁检测和回滚策略 ：
- 允许数据库自动回滚一个死锁事务，但这样可能会导致部分事务丢失数据，需要在应用层进行适当处理。（使用）
1. 使用乐观锁和悲观锁 ：
- 在合适的场景下，使用乐观锁（例如通过版本号或时间戳控制并发）来减少对锁的依赖。(使用)
- 使用悲观锁时，确保锁的范围和时间尽量小。
#### 五、最佳实践：死锁的发生与解决

死锁发生场景1： 并发插入相同唯一索引，多个线程互相持有部分锁，如A线程获取了行锁，B线程获取了间隙锁，导致互相等待释放，造成死锁。
表结构如下:
CREATE TABLE t_inventory_push_queue (
id bigint NOT NULL AUTO_INCREMENT,
puid int DEFAULT NULL COMMENT '用户id',
platform varchar(20) DEFAULT NULL COMMENT '平台',
shop_id bigint DEFAULT NULL COMMENT '店铺ID',
sku_id bigint DEFAULT NULL COMMENT 'sku主键id',
product_id varchar(200) DEFAULT NULL COMMENT '平台产品id',
variant_id varchar(200) DEFAULT NULL COMMENT '平台变种id',
sync_rule varchar(5000) DEFAULT NULL COMMENT '库存规则',
status smallint DEFAULT '0' COMMENT '0-未推送/推送失败 1-已推送待消费 2-推送中',
warehouse_id bigint DEFAULT NULL COMMENT '仓库id',
is_group smallint DEFAULT '0' COMMENT '0 非组合、1 是组合',
create_time datetime(3) DEFAULT CURRENT_TIMESTAMP(3) COMMENT '创建时间',
update_time datetime(3) DEFAULT CURRENT_TIMESTAMP(3) COMMENT '更新时间',
PRIMARY KEY ( id ),
UNIQUE KEY idx_p_s_p_v_s ( puid , shop_id , sku_id , product_id , variant_id , status )
) ENGINE=InnoDB AUTO_INCREMENT=1470728 DEFAULT CHARSET=utf8 COMMENT='库存联动同步队列';

![Q6CqdQlGyoLj.png](images/Q6CqdQlGyoLj.png)

![U7rhderxDoHa.png](images/U7rhderxDoHa.png)

一条insert语句涉及的锁：

- 插入意向锁 ：在该唯一索引上设置插入意向锁，表明事务打算在该索引上插入数据。
插入意向锁其实是一种特殊的 gap lock，但是它不会阻塞其他锁。
A.通常insert语句，加的是行锁，排它锁
B.在insert之前，先通过插入意向锁，判断是否可以插入（仅会被gap lock阻塞）
C .当插入唯一冲突时，在重复索引上添加读锁
D .原因如下：
- 事务1 插入成功未提交，获取了排它锁，但是事务1最终可能会回滚，所以其他重复插入事务不应该直接失败，这个时候他们改为申请读锁
- 唯一索引锁（Unique Lock，X） ：如果插入的值位于索引中的一个间隙位置，可能会加上间隙锁，防止其他事务插入相同的值。
- 行锁 ：锁住刚插入的记录，防止其他事务修改或删除该记录
在并发 INSERT 的情况下，通常不会发生死锁，特别是当插入的值没有冲突时。然而，如果多个事务试图插入相同的唯一索引值，可能会引发死锁，因为它们会互相等待对方释放锁，当然，并发情况下，insert,delete,update 如果唯一索引相同，都会因为相互等待对方释放锁造成死锁。

场景复现：

![PHYedFlguobJ.png](images/PHYedFlguobJ.png)

### 锁的类型和获取过程：

1. session1 获取插入锁：- session1 在插入 (1, 1, 1, 1, 1, 1, 'a') 时会获取 插入锁，该锁阻止其他事务插入相同的唯一索引键值。
1. session2 获取插入意向锁和共享锁：- 当 session2 执行 insert 语句插入 (2, 1, 1, 1, 1, 1, 'b') 时，MySQL 会首先获取 插入意向锁 来标识它准备在该索引位置插入数据。
- 接着，session2 需要检查是否有相同的索引键值存在，检查时会加 共享锁，以保证在此过程中读取的数据不被其他事务修改。
1. session3 获取插入意向锁和共享锁：- 假设 session3 执行 insert 语句，尝试插入 (3, 1, 1, 1, 1, 1, 'c')，它也需要首先获取 插入意向锁 和 共享锁 来检查唯一索引。
- 如果 session2 已经被阻塞，它也会在相同的索引键上获取共享锁。
### 死锁情况分析：

死锁发生的根本原因是两个事务（或者多个事务）之间互相等待对方释放锁，最终导致无法继续执行。具体来说，假设 session2 和 session3 都已经在等待 session1 释放它持有的插入锁，并且它们自己都持有共享锁，接下来发生死锁的条件可能如下：

1. session1 提交事务后，释放了对唯一索引的锁，允许 session2 或 session3 继续插入数据。
1. session2 和 session3 都获取了共享锁并且等待插入锁的释放。当 session1 释放锁后，它们都可以继续执行，但是这时，如果一个事务试图获取排他锁（Exclusive Lock），它会阻塞其他事务，尤其是在排他锁（比如对于同一行的锁）与共享锁之间发生冲突时。
1. 如果其中一个事务（例如 session2）请求了排他锁，而 session3 拥有共享锁，这时候 session2 需要等待 session3 释放共享锁；同时，session3 可能在等待 session2 释放共享锁或其他资源，形成循环依赖，从而导致死锁。
![Um5LdN5njogN.png](images/Um5LdN5njogN.png)

![CAmudEs5joil.png](images/CAmudEs5joil.png)

![A6KpdV3WboW9.png](images/A6KpdV3WboW9.png)

1. 
#### 第二个事务 (TRANSACTION 7368)

- 事务 7368 正在插入数据到 test.push_queue 表。
- 它持有多个锁：- 表锁（IX，意向排他锁，表示其他事务只能在这张表上进行查询或插入，但不能对同一行进行修改）。
- 索引锁（S，共享锁，表示其他事务可以读取但不能修改该记录）。
- 行锁（X，排他锁，表示其他事务不能对该行进行修改）。
#### 第三个事务 (TRANSACTION 7369)

- 事务 7369 也在插入数据到同一张表。
- 它当前持有：- 索引锁（S，共享锁），表示它允许其他事务读取该记录，但不能修改该记录。
- 它正等待获取一个排他锁（X，表示想要修改该记录，但被事务 7368 持有的锁阻止）。
#### 锁等待

- 事务 7368 正在等待 事务 7369 释放它持有的共享锁 (S)，这样它就可以获取排他锁 (X) 来插入数据。
- 事务 7369 正在等待 事务 7368 释放它的排他锁 (X)，才能获取插入意向锁。
#### 回滚事务 (3)

- 因为发生了死锁，MySQL 自动回滚了事务 7369。事务 7369 被回滚的原因是它在等待一个已经被事务 7368 持有的锁，而事务 7368 也在等待事务 7369 的锁，形成了死锁。
#### 事务 7368 的状态

- 事务 7368 仍然处于活动状态，并持有多个锁。
- 它持有 IX（意向排他锁）和多个行锁（S 和 X）。

优化方案:
- insert时，加 on duplicate key update 唯一索引 或id ，如果唯一索引存在，不会插入会更新存在的。:insert into t_inventory_push_queue (puid, shop_id, sku_id, product_id, variant_id, status) VALUES (1, 2, 3, 'product', 'variant', 0) ON DUPLICATE KEY UPDATE status=2;（不适用，因为返回的数量1可能是更新，也可能是创建，如果是更新，之前可能已经发送成功了，一直循环。）
- 生成流水，异步生成队列，可能会有相同唯一索引生成队列任务，可以采用分布式锁，保证相同索引的场景下，只有一个队列任务
- 死锁发生后，捕获异常，然后业务处理，延迟处理等。
![We6edFgSdo11.png](images/We6edFgSdo11.png)

死锁发生场景2: kafka发送消息后，异步回调update 更新 队列表状态 和 消费者批量消费消息，批量delete 会操作多个 同一条记录，导致死锁。

![G4GrdRYJIoWR.png](images/G4GrdRYJIoWR.png)

消费出来后，删除队列表任务数据

![ETyLda72Wox5.png](images/ETyLda72Wox5.png)

优化方案:

- 将delete 批量可以改为单个，减小锁的粒度，避免长时间获取锁
- 死锁发生后，捕获异常，然后业务处理（使用中）
![KxeudeipxoX8.png](images/KxeudeipxoX8.png)

- 采取乐观锁：在delete和update时，将唯一索引作为条件去更新删除。
![LMCidnnICo2Z.png](images/LMCidnnICo2Z.png)

![WtizdiLIKoxh.png](images/WtizdiLIKoxh.png)

#### 死锁原因：锁顺序导致锁冲突，互相等待造成死锁

- 在事务 A 执行索引查找并试图获取锁时，事务 B 可能已经持有了与该索引相关的锁（行锁或间隙锁），反之亦然。
- 由于两个事务都在尝试操作相同的索引值，并且都需要获取锁，MySQL 将进入等待状态。
- 事务 A 正在等待事务 B 释放它所持有的锁，事务 B 正在等待事务 A 释放它所持有的锁，形成了一个 循环等待 的情况，即：
- 事务 A 等待事务 B 释放索引锁。
- 事务 B 等待事务 A 释放索引锁。
通过优化事务设计、缩短锁持有时间、避免重复插入(ON DUPLICATE KEY UPDATE 唯一索引的字段，值)等方法，可以减少死锁的发生。
#### 实践的方案：

- 死锁检测和策略：在insert时，捕获死锁异常，延迟插入处理。
- 采取乐观锁：在update 更新状态 或者delete时,增加status条件，充当乐观锁概念。
---

### 总结

- 死锁 是数据库系统中常见的问题，通过合理设计索引，锁策略（乐观锁、悲观锁等）和事务管理策略可以有效地减少死锁发生的概率。
- 死锁发生时可以通过 SHOW ENGINE INNODB STATUS 或者开启死锁日志查看日志 等命令来诊断，并通过优化查询、增加事务的并发处理能力等方式加以解决。
- 死锁发生后，可以捕获死锁异常，然后自定义业务处理。
