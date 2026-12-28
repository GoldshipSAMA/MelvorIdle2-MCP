# 灵巧（Agility，含障碍 Max Hit 与捷径）

> 实体 ID：`MelvorBase:Agility` | 赛道：38 | 路线：61 | 障碍：370 | 技巧：5
> **死亡风险警示**：灵巧障碍失败会受到 `1 ~ Damage` 点随机伤害（`Damage` 即该障碍的 **Max Hit**）。若灵巧中 HP 归零死亡，会**随机销毁一件已装备的灵巧工具带物品**（或 10% 堆叠道具）！
> 游戏自带 Auto-Eat 默认仅在 **25% Max HP**（Auto Eat 2 = 30%，Auto Eat 3 = 35%）触发。当赛道 **Max Hit ≥ Auto-Eat 阈值血量** 时，自带 Auto-Eat **无法保证存活**，规划时必须选择更安全赛道或启用调度器 `safety.proactive_eat: true`！

## 技巧（Techniques）

| ID | 名称 | 上限 | 难度达标加成（DifficultyMetBonuses） |
|---|---|---|---|
| `MelvorBase:Climbing` | 攀爬 | Lv.40 | Agility.RepeatFailedObstacleChance +20.0% |
| `MelvorBase:Jumping` | 跳跃 | Lv.40 | Agility.FlatObstacleRewardQuantity +1 |
| `MelvorBase:Evading` | 躲避 | Lv.40 | Agility.PercentInterval -8.0% |
| `MelvorBase:Balancing` | 平衡 | Lv.40 | Agility.FlatTrapSuccessChance +15.0% |
| `MelvorBase:Rappelling` | 绳降 | Lv.40 | Agility.SkipObstacleChance +10.0% |

## 赛道与路线总览（含障碍 Max Hit）

| 赛道 ID | 名称 | 路线 ID | 地点 | 等级 | 经验/技巧XP | 障碍数(陷阱) | **Max Hit** | 路线总伤害 | 难度范围 | 涉及技巧 | 入场费 / 需求 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `MelvorBase:Climb1` | 攀爬1 | `Climb1SimplePath` | 攀爬训练场 | 1 | 3/5 | 2 | **25** | 50 | 2-3 | Climbing |  |
| `MelvorBase:Climb2` | 攀爬2 | `Climb2SimplePath` | 攀爬训练场 | 5 | 3/7 | 3 | **32** | 96 | 4-5 | Climbing |  |
| `MelvorBase:Climb3` | 攀爬3 | `Climb3SimplePath` | 攀爬训练场 | 10 | 13/19 | 3 | **42** | 126 | 6-8 | Climbing |  |
| `MelvorBase:Climb3` | 攀爬3 | `Climb3AdvancedPath` | 攀爬训练场 | 10 | 10/19 | 3 | **42** | 126 | 7-8 | Climbing, Jumping |  |
| `MelvorBase:Jump1` | 跳跃1 | `Jump1SimplePath` | 跳跃训练场 | 10 | 8/10 | 2 | **42** | 84 | 3-4 | Jumping |  |
| `MelvorBase:Arena1` | 竞技场1 | `Arena1AdvancedPath` | 灵巧竞技场 | 20 | 96/0 | 6 (1陷阱) | **62** | 372 | 10-13 | Climbing, Jumping | 5× 竞技场入场券 |
| `MelvorBase:Jump2` | 跳跃2 | `Jump2SimplePath` | 跳跃训练场 | 25 | 34/31 | 3 | **72** | 216 | 13-14 | Jumping |  |
| `MelvorBase:Jump2` | 跳跃2 | `Jump2AdvancedPath` | 跳跃训练场 | 25 | 24/31 | 3 | **72** | 216 | 12-15 | Evading, Jumping |  |
| `MelvorBase:Evade1` | 躲避1 | `Evade1SimplePath` | 躲避训练场 | 25 | 17/13 | 2 | **72** | 144 | 3-4 | Evading |  |
| `MelvorBase:Climb4` | 攀爬4 | `Climb4SimplePath` | 攀爬训练场 | 30 | 55/44 | 4 | **82** | 328 | 18-19 | Climbing |  |
| `MelvorBase:Climb4` | 攀爬4 | `Climb4AdvancedPath` | 攀爬训练场 | 30 | 52/44 | 4 | **82** | 328 | 16-20 | Climbing, Evading |  |
| `MelvorBase:Arena2` | 竞技场2 | `Arena2AdvancedPath` | 灵巧竞技场 | 40 | 236/0 | 7 (1陷阱) | **102** | 714 | 18-22 | Climbing, Evading, Jumping | 10× 竞技场入场券 |
| `MelvorBase:Evade2` | 躲避2 | `Evade2SimplePath` | 躲避训练场 | 40 | 74/49 | 4 | **102** | 408 | 12-15 | Evading |  |
| `MelvorBase:Evade2` | 躲避2 | `Evade2AdvancedPath` | 躲避训练场 | 40 | 102/49 | 4 | **102** | 408 | 12-16 | Evading, Jumping |  |
| `MelvorBase:Jump3` | 跳跃3 | `Jump3SimplePath` | 跳跃训练场 | 45 | 91/111 | 4 | **112** | 448 | 16-19 | Jumping |  |
| `MelvorBase:Jump3` | 跳跃3 | `Jump3AdvancedPath` | 跳跃训练场 | 45 | 92/111 | 4 | **112** | 448 | 16-20 | Climbing, Jumping |  |
| `MelvorBase:AbyssalVaultEscape` | 逃离深渊宝库 | `AbyssalVaultEscapeAdvancedPath` | 深渊宝库 | 45 | 400/0 | 10 (1陷阱) | **102** | 1020 | 18-22 | Climbing, Evading, Jumping |  |
| `MelvorBase:NightClimb` | 夜间攀爬 | `NightClimbAdvancedPath` | 夜间冲刺 | 50 | 369/0 | 10 | **147** | 1470 | 24-26 | Climbing, Evading, Jumping |  |
| `MelvorBase:Climb5` | 攀爬5 | `Climb5SimplePath` | 攀爬训练场 | 50 | 185/132 | 6 | **147** | 882 | 22-27 | Climbing |  |
| `MelvorBase:Climb5` | 攀爬5 | `Climb5AdvancedPath` | 攀爬训练场 | 50 | 196/132 | 6 | **147** | 882 | 22-26 | Climbing, Jumping |  |
| `MelvorBase:Balance1` | 平衡1 | `Balance1SimplePath` | 平衡训练场 | 55 | 74/28 | 2 | **159** | 318 | 4-5 | Balancing |  |
| `MelvorBase:AshenLandsTrail` | 灰烬之地小径 | `AshenLandsTrailAdvancedPath` | 隐秘小径 | 60 | 1105/0 | 9 (3陷阱) | **195** | 1755 | 25-30 | Balancing, Climbing, Evading, Jumping | BankItemFound: 1× 灰烬之地地图 |
| `MelvorBase:SinewChasm` | 筋腱裂谷 | `SinewChasmAdvancedPath` | 沉没之塔 | 60 | 800/0 | 6 (6陷阱) | **171** | 1026 | 28-33 |  |  |
| `MelvorBase:FleshboundPassage` | 血肉通道 | `FleshboundPassageAdvancedPath` | 沉没之塔 | 60 | 800/0 | 10 | **171** | 1710 | 25-30 | Balancing, Climbing, Evading, Jumping |  |
| `MelvorBase:Evade3` | 躲避3 | `Evade3SimplePath` | 躲避训练场 | 60 | 244/255 | 5 | **171** | 855 | 20-24 | Evading |  |
| `MelvorBase:Evade3` | 躲避3 | `Evade3AdvancedPath` | 躲避训练场 | 60 | 238/255 | 5 | **171** | 855 | 20-23 | Climbing, Evading |  |
| `MelvorBase:Jump4` | 跳跃4 | `Jump4SimplePath` | 跳跃训练场 | 65 | 360/406 | 6 | **183** | 1098 | 22-28 | Jumping |  |
| `MelvorBase:Jump4` | 跳跃4 | `Jump4AdvancedPath` | 跳跃训练场 | 65 | 362/406 | 6 | **183** | 1098 | 23-29 | Balancing, Jumping |  |
| `MelvorBase:Climb6` | 攀爬6 | `Climb6SimplePath` | 攀爬训练场 | 70 | 449/516 | 7 | **195** | 1365 | 25-31 | Climbing |  |
| `MelvorBase:Climb6` | 攀爬6 | `Climb6AdvancedPath` | 攀爬训练场 | 70 | 478/516 | 7 | **195** | 1365 | 26-29 | Climbing, Rappelling |  |
| `MelvorBase:MoonlightDash` | 月下疾驰 | `MoonlightDashAdvancedPath` | 夜间冲刺 | 70 | 870/0 | 12 | **195** | 2340 | 32-34 | Balancing, Climbing, Evading, Jumping |  |
| `MelvorBase:Arena3` | 竞技场3 | `Arena3AdvancedPath` | 灵巧竞技场 | 70 | 1012/0 | 8 (2陷阱) | **195** | 1560 | 28-34 | Balancing, Climbing, Evading, Jumping | 20× 竞技场入场券 |
| `MelvorBase:Rappell1` | 绳降1 | `Rappell1SimplePath` | 绳降训练场 | 70 | 153/40 | 2 | **195** | 390 | 4-5 | Rappelling |  |
| `MelvorBase:Balance2` | 平衡2 | `Balance2SimplePath` | 平衡训练场 | 75 | 411/336 | 5 | **207** | 1035 | 16-18 | Balancing |  |
| `MelvorBase:Balance2` | 平衡2 | `Balance2AdvancedPath` | 平衡训练场 | 75 | 424/336 | 5 | **207** | 1035 | 16-19 | Balancing, Rappelling |  |
| `MelvorBase:DenseCaveTrail` | 密岩洞窟小径 | `DenseCaveTrailAdvancedPath` | 隐秘小径 | 80 | 1546/0 | 10 (2陷阱) | **255** | 2550 | 28-33 | Balancing, Climbing, Jumping, Rappelling | BankItemFound: 1× 密岩洞窟地图 |
| `MelvorBase:Evade4` | 躲避4 | `Evade4SimplePath` | 躲避训练场 | 80 | 560/812 | 7 | **255** | 1785 | 25-32 | Evading |  |
| `MelvorBase:Evade4` | 躲避4 | `Evade4AdvancedPath` | 躲避训练场 | 80 | 643/812 | 7 | **255** | 1785 | 26-31 | Evading, Rappelling |  |
| `MelvorBase:Rappell2` | 绳降2 | `Rappell2SimplePath` | 绳降训练场 | 83 | 477/369 | 5 | **266** | 1330 | 16-20 | Rappelling |  |
| `MelvorBase:Rappell2` | 绳降2 | `Rappell2AdvancedPath` | 绳降训练场 | 83 | 479/369 | 5 | **266** | 1330 | 16-21 | Climbing, Rappelling |  |
| `MelvorBase:ToragGroundsTrail` | 托拉格栖息地小径 | `ToragGroundsTrailAdvancedPath` | 隐秘小径 | 85 | 1558/0 | 10 (3陷阱) | **269** | 2690 | 31-38 | Balancing, Evading, Jumping, Rappelling | BankItemFound: 1× 托拉格栖息地地图 |
| `MelvorBase:Jump5` | 跳跃5 | `Jump5SimplePath` | 跳跃训练场 | 85 | 624/698 | 7 | **269** | 1883 | 25-30 | Jumping |  |
| `MelvorBase:Jump5` | 跳跃5 | `Jump5AdvancedPath` | 跳跃训练场 | 85 | 719/698 | 7 | **269** | 1883 | 26-31 | Jumping, Rappelling |  |
| `MelvorBase:Balance3` | 平衡3 | `Balance3SimplePath` | 平衡训练场 | 87 | 622/696 | 7 | **276** | 1932 | 25-32 | Balancing |  |
| `MelvorBase:Balance3` | 平衡3 | `Balance3AdvancedPath` | 平衡训练场 | 87 | 824/696 | 7 | **276** | 1932 | 26-33 | Balancing, Climbing |  |
| `MelvorBase:MidnightEscape` | 午夜逃脱 | `MidnightEscapeAdvancedPath` | 夜间冲刺 | 90 | 1482/0 | 15 | **283** | 4245 | 41-41 | Balancing, Climbing, Evading, Jumping, Rappelling |  |
| `MelvorBase:Climb7` | 攀爬7 | `Climb7SimplePath` | 攀爬训练场 | 90 | 750/1001 | 8 | **283** | 2264 | 33-37 | Climbing |  |
| `MelvorBase:Climb7` | 攀爬7 | `Climb7AdvancedPath` | 攀爬训练场 | 90 | 971/1001 | 8 | **283** | 2264 | 31-38 | Climbing, Evading, Jumping |  |
| `MelvorBase:Arena4` | 竞技场4 | `Arena4AdvancedPath` | 灵巧竞技场 | 90 | 2009/0 | 10 (2陷阱) | **283** | 2830 | 36-40 | Balancing, Climbing, Jumping, Rappelling | 25× 竞技场入场券 |
| `MelvorBase:Jump6` | 跳跃6 | `Jump6SimplePath` | 跳跃训练场 | 92 | 783/1094 | 8 | **290** | 2320 | 32-38 | Jumping |  |
| `MelvorBase:Jump6` | 跳跃6 | `Jump6AdvancedPath` | 跳跃训练场 | 92 | 829/1094 | 8 | **290** | 2320 | 31-39 | Balancing, Climbing, Jumping |  |
| `MelvorBase:Evade5` | 躲避5 | `Evade5SimplePath` | 躲避训练场 | 93 | 932/1033 | 8 | **294** | 2352 | 30-38 | Evading |  |
| `MelvorBase:Evade5` | 躲避5 | `Evade5AdvancedPath` | 躲避训练场 | 93 | 1016/1033 | 8 | **294** | 2352 | 31-38 | Evading, Jumping, Rappelling |  |
| `MelvorBase:Balance4` | 平衡4 | `Balance4SimplePath` | 平衡训练场 | 94 | 883/934 | 8 | **297** | 2376 | 31-38 | Balancing |  |
| `MelvorBase:Balance4` | 平衡4 | `Balance4AdvancedPath` | 平衡训练场 | 94 | 1120/934 | 8 | **297** | 2376 | 31-38 | Balancing, Evading, Jumping |  |
| `MelvorBase:Rappell3` | 绳降3 | `Rappell3SimplePath` | 绳降训练场 | 95 | 967/750 | 8 | **297** | 2376 | 30-38 | Rappelling |  |
| `MelvorBase:Rappell3` | 绳降3 | `Rappell3AdvancedPath` | 绳降训练场 | 95 | 1106/750 | 8 | **297** | 2376 | 31-39 | Balancing, Evading, Rappelling |  |
