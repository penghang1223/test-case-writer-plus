### 日期：2024/10/xx 反馈人：xxx

#### 案例1

问题：

建议：

#### 案例2

问题：

建议：

### 日期：2024/10/16 反馈人：邓全华

#### 案例1

问题： 

![Bv7TdjyxtoD9.png](images/Bv7TdjyxtoD9.png)

推荐： 使用展开运算符号

#### 案例2

问题：

![Wii6ddSldoZC.png](images/Wii6ddSldoZC.png)

建议：

substr 方法在 JavaScript 中仍然可以使用，但它已被标记为不推荐使用（deprecated）。这意味着虽然它在大多数浏览器中仍然可用，但可能在未来的版本中被移除。因此，建议使用其他字符串方法，如 substring 或 slice，来替代 substr

- substring(startIndex, endIndex): 提取字符串中介于两个指定下标之间的字符。
- slice(startIndex, endIndex): 提取字符串的一部分，并返回一个新的字符串。
这两种方法都可以实现类似于 substr 的功能，并且是推荐的替代方案。

### 日期：2024/10/23 反馈人：陈育东

#### 案例1

问题：

![Ghfldx57mouf.png](images/Ghfldx57mouf.png)

建议：

这里 || 左侧实际是新建了个对象，所以右侧的赋值已经是无效代码了

#### 案例2

问题：

![Ao3fdS7ogoNH.png](images/Ao3fdS7ogoNH.png)

建议：

两个case结果执行的是相同的代码，可合在一起无需重复写

### 日期：2024/10/23 反馈人：田洪杰

#### 案例1

问题：

![TSUidK73hohM.png](images/TSUidK73hohM.png)

建议：

这里使用的嵌套写法，应该直接if else连着写就可以了，方便理解

#### 案例2

问题：

![X2QgduzSPo5V.png](images/X2QgduzSPo5V.png)

建议：

嵌套的三元表达式，将深层的三元表达式单独提出来

### 日期：2024/10/23 反馈人：杨尘立

#### 案例1

问题：

![A7Ejd6BbmoWi.png](images/A7Ejd6BbmoWi.png)

建议：

这里使用的可选链表达式"?." ，代码更加简洁

#### 案例2

问题：

![SlXFd7tOTosA.png](images/SlXFd7tOTosA.png)

建议：

if 不建议嵌套写在 else 中，建议使用 else if 代码逻辑结构更加清晰

### 日期：2024/10/23 反馈人：杨尘立

#### 案例1

问题：

![LTybdrWexoVA.png](images/LTybdrWexoVA.png)

建议：

**在大多数编程语言中，默认参数通常被放在参数列表的最后**。这样做的主要原因是，当调用函数或方法时，可以省略尾部的默认参数，只提供需要的参数值，而不必为每个参数都提供值。这种方式使得函数调用更加灵活，能够简化代码的编写

#### 案例2

问题：

![WQX3dnQyGoFQ.png](images/WQX3dnQyGoFQ.png)

建议：

推荐使用更加简洁的可选链表达式"?." 

