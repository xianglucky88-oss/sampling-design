# sampling-design

面向模型评估样本和 CPU 蒙特卡洛回归的算法库。覆盖抽样计划、随机数映射、加权估计和有限样本诊断。种子由调用方控制。

运行环境使用 CPython 3.11.2，包的运行只依赖标准库。直接从仓库根目录导入即可。

```sh
python3 -m compileall -q sampling_design
python3 -m unittest discover -s tests -v
docker build -t sampling-design .
docker run --rm sampling-design
```

各入口的小规模参考用例如下。每节的三个链接依次指向输入契约、算法和调用方消费的结果。

## `neyman`

有限总体的方差最小样本配额

小层必覆盖、有限容量与连续近似之间的偏差

[stratum_capacity](sampling_design/stratum_capacity.py) · [variance_gains](sampling_design/variance_gains.py) · [neyman_plan](sampling_design/neyman_plan.py)

```python
from sampling_design import neyman
result = neyman({'easy':(2,0), 'hard':(4,3)}, 3)
# ({'easy': 1, 'hard': 2}, 1.0)
```

## `systematic_pps`

不等概率系统抽样

零权重、必选项与恰好落在累积边界的样本

[inclusion_sizes](sampling_design/inclusion_sizes.py) · [sample_thresholds](sampling_design/sample_thresholds.py) · [pps_draw](sampling_design/pps_draw.py)

```python
from sampling_design import systematic_pps
result = systematic_pps({'a':'.25','b':'.75','c':'1'}, 2, '.25')
# (('b', 0.75), ('c', 1))
```

## `population_total`

独立入样总体总量估计

低包含率和大观测量共同出现时的方差语义

[observed_units](sampling_design/observed_units.py) · [inverse_inclusion](sampling_design/inverse_inclusion.py) · [population_estimate](sampling_design/population_estimate.py)

```python
from sampling_design import population_total
result = population_total([('a',2,.5),('b',3,1)])
# (7.0, 8.0)
```

## `control_variate`

控制变量方差缩减

独立试点估计和常量控制变量下的无偏性

[pilot_groups](sampling_design/pilot_groups.py) · [pilot_slope](sampling_design/pilot_slope.py) · [controlled_mean](sampling_design/controlled_mean.py)

```python
from sampling_design import control_variate
result = control_variate([(2,1),(4,2)], [(6,3),(8,4)], 2)
# (4.0, 2.0, 0.0)
```

## `importance`

对数重要性权重的有效样本诊断

平移不变性、权重退化及零权重样本

[weighted_observations](sampling_design/weighted_observations.py) · [weight_normalization](sampling_design/weight_normalization.py) · [importance_summary](sampling_design/importance_summary.py)

```python
from sampling_design import importance
result = importance([(2,-10000),(4,-10000)])
# {'mean': 3.0, 'effective_n': 2.0, 'largest_share': 0.5}
```

## `halton`

Halton 低差异序列

跨 worker 交错分配时的样本全集和序号

[halton_parameters](sampling_design/halton_parameters.py) · [digit_reversal](sampling_design/digit_reversal.py) · [halton_points](sampling_design/halton_points.py)

```python
from sampling_design import halton
result = halton((2,3), 0, 3)
# ((0.0, 0.0), (0.5, 0.3333333333333333), (0.25, 0.6666666666666666))
```

## `latin_grid`

拉丁超立方分层设计

加入边际约束后的一维覆盖与确定性

[latin_permutations](sampling_design/latin_permutations.py) · [cell_coordinates](sampling_design/cell_coordinates.py) · [latin_points](sampling_design/latin_points.py)

```python
from sampling_design import latin_grid
result = latin_grid(1, 2, 7)
# ((0.5, 0.5),)
```

## `antithetic`

反变量模拟及配对误差

按独立配对而非单次观察核算不确定性

[uniform_complements](sampling_design/uniform_complements.py) · [paired_reductions](sampling_design/paired_reductions.py) · [antithetic_summary](sampling_design/antithetic_summary.py)

```python
from sampling_design import antithetic
result = antithetic([(.25,),(.75,)], lambda point: point[0])
# (0.5, 0.0, 2)
```

## `rejection`

预算内的拒绝抽样

耗尽候选、拒绝空集及包络失效时的对外结果

[envelope_weights](sampling_design/envelope_weights.py) · [rejection_trials](sampling_design/rejection_trials.py) · [bounded_simulation](sampling_design/bounded_simulation.py)

```python
from sampling_design import rejection
result = rejection([('a',0),('b',1),('c',2)], [.0,.25,.9], 2, 3)
# (('b', 'c'), 3)
```

## `block_means`

串行蒙特卡洛误差的批均值估计

非整块尾部与相关样本下的报告规则

[stationary_blocks](sampling_design/stationary_blocks.py) · [batch_mean_variance](sampling_design/batch_mean_variance.py) · [correlation_report](sampling_design/correlation_report.py)

```python
from sampling_design import block_means
result = block_means([0,2,2,4,100], 2)
# {'mean': 2.0, 'standard_error': 1.0, 'blocks': 2, 'remainder': 1}
```

## `StratifiedRun` 可恢复的两阶段抽样

```python
from sampling_design import StratifiedDesign, StratifiedRun, run_stratified

population = {"east": (2, 4, 1, 8, 3), "west": (4, 7, 3, 9, 1)}
design = StratifiedDesign(tuple((key, len(rows)) for key, rows in population.items()),
                         budget=8, pilot_per_stratum=2, seed=17)
report = run_stratified(design, lambda key, unit: population[key][unit])
print(report.total, report.standard_error)

run = StratifiedRun(design)
request = run.next_request()
run.observe(request, population[request.stratum][request.unit])
resumed = StratifiedRun.restore(design, run.journal)
assert resumed.next_request() == run.next_request()
```

运行器先抽各层试点样本，再按剩余容量和试点方差确定正式样本配额。各非空剩余层至少抽两份或做普查。每个请求含阶段、层、序号和零基总体索引，可通过日志按相同设计恢复。惰性 Fisher–Yates 仅为已抽取单元维护交换状态，无需预先构造全量索引。

估算将试点样本作为已知部分，用正式无放回样本估算余下总体，并计算有限总体方差。堆按边际收益分配额外配额，结合整数穷举测试验证容量和配额约束。
