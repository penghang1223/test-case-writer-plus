# ABC分析 - 测试用例集

## 版本信息
- 版本: 2026-05-19-1
- 生成日期: 2026-05-19
- 模式: 深度模式 (Deep)
- 用例总数: 142

## 优先级分布
| 优先级 | 数量 | 占比 | 目标 |
|--------|------|------|------|
| P0 | 37 | 26.1% | 20-30% |
| P1 | 39 | 27.5% | 25-35% |
| P2 | 36 | 25.4% | 20-30% |
| P3 | 30 | 21.1% | 15-25% |

## 模块覆盖
1. ABC分类计算逻辑 (12条)
2. API参数校验 (14条)
3. 汇总接口 (9条)
4. 分页接口与报表 (15条)
5. 导出功能 (9条)
6. 数据源与定时任务 (6条)
7. 筛选条件 (19条)
8. 图表与可视化 (8条)
9. 汇总卡片 (5条)
10. 并发与性能 (7条)
11. 跨租户隔离与权限 (6条)
12. 灰度发布 (6条)
13. 产品变种特定逻辑 (6条)
14. 边界值与异常场景 (8条)
15. 历史数据与26年数据 (3条)
16. 极端与兼容场景 (9条)
17. 歧义问题清单 (10条)

## API覆盖
- /statistics/product-abc-summary ✓
- /statistics/product-abc-page ✓
- /statistics/product-abc-export ✓
- /statistics/variation-abc-summary ✓
- /statistics/variation-abc-page ✓
- /statistics/variation-abc-export ✓
- /api/statistics/grayscale/abc-analysis ✓

## 文件说明
- ABC分析-xmind.md: XMind可导入的Markdown格式测试用例
- README.md: 本说明文件
