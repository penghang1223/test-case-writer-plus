---
entity: inventory
module: inventory
updated_at: 2026-05-09
---

# Inventory 状态机

## 1. 库存操作事件

库存没有传统的"状态"，而是通过操作事件产生变更：

| 操作 | 标识 | availableQty | occupiedQty | totalQty |
|------|------|--------------|-------------|----------|
| 创建 | create | 0 | 0 | 0 |
| 入库 | receive | +N | 不变 | +N |
| 占用 | occupy | -N | +N | 不变 |
| 释放 | release | +N | -N | 不变 |
| 扣减(发货) | deduct | 不变 | -N | -N |
| 调整 | adjust | +/-N | 不变 | +/-N |

## 2. 约束规则

- [INV-001] availableQty >= 0（可用库存不能为负）
- [INV-002] occupiedQty >= 0（占用库存不能为负）
- [INV-003] totalQty = availableQty + occupiedQty（恒等式）
- [INV-004] 占用时 availableQty 必须 >= 占用数量
- [INV-005] 释放时 occupiedQty 必须 >= 释放数量
- [INV-006] 扣减时 occupiedQty 必须 >= 扣减数量

## 3. 异常场景

| 场景 | 预期行为 |
|------|----------|
| 可用库存不足时占用 | 拦截并返回错误 |
| 并发占用同一库存 | 加锁或 CAS 保证一致性 |
| 占用后释放超过占用量 | 拦截并返回错误 |
| 入库数量为负 | 拦截并返回错误 |

## 4. 测试关注点

- [ ] 所有操作事件后的数量计算是否正确
- [ ] 约束规则是否严格保证
- [ ] 并发操作的原子性
- [ ] 操作流水是否正确记录
- [ ] 库存同步后的数据一致性
