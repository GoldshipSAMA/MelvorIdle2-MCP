# 采矿（Mining）

> 实体 ID：`MelvorBase:Mining` | 组件：`Action` | 矿点：28
> **重要机制**：采矿每次挥镐耗时 `BaseInterval`，但**只有 `BaseProductChance` 的概率敲出矿石**（期望单矿耗时 ≈ `interval / chance`，实际受工具与全局加成提升）。

| ID | 名称 | 分类 | 等级 | 经验 | 挥镐间隔(s) | 破岩率 | 期望单矿(s) | 产物 | 额外/稀有掉落 |
|---|---|---|---|---|---|---|---|---|---|
| `MelvorBase:Stone` | 石头 | Ore | 1 | 3 | 1.5 | 40.0% | 3.8 | 石头 |  |
| `MelvorBase:Clay` | 陶土 | Ore | 3 | 4 | 1.5 | 33.3% | 4.5 | 陶土 |  |
| `MelvorBase:CopperOre` | 铜矿石 | Ore | 5 | 6 | 1.5 | 30.0% | 5.0 | 铜矿石 | 晶洞石 (0.25%) |
| `MelvorBase:RuneEssence` | 符文精华 | Essence | 8 | 5 | 1.5 | 33.3% | 4.5 | 2× 符文精华 |  |
| `MelvorBase:StoneDebris` | 碎石堆 | Quests | 10 | 25 | 1.5 | 2.0% | 75.0 | 20× 石头 |  |
| `MelvorBase:IronOre` | 铁矿石 | Ore | 10 | 10 | 1.5 | 24.0% | 6.2 | 铁矿石 | 晶洞石 (0.25%) |
| `MelvorBase:Topaz` | 黄宝石矿脉 | Gem | 12 | 29 | 1.5 | 8.0% | 18.8 | 未加工的黄宝石 |  |
| `MelvorBase:Sulfur` | 硫磺 | Quests | 18 | 13 | 1.5 | 10.0% | 15.0 | 硫磺 |  |
| `MelvorBase:SilverOre` | 银矿石 | Ore | 18 | 12 | 1.5 | 22.0% | 6.8 | 银矿石 | 晶洞石 (0.25%) |
| `MelvorBase:Coal` | 煤炭 | Ore | 25 | 10 | 1.5 | 33.0% | 4.5 | 煤炭 |  |
| `MelvorBase:FallenStar` | 坠星 | Ore | 30 | 13 | 1.5 | 25.0% | 6.0 | 星尘 |  |
| `MelvorBase:Sapphire` | 蓝宝石矿脉 | Gem | 32 | 46 | 1.5 | 7.0% | 21.4 | 未加工的蓝宝石 |  |
| `MelvorBase:MithrilOre` | 秘银矿石 | Ore | 35 | 22 | 1.5 | 15.0% | 10.0 | 秘银矿石 | 晶洞石 (0.25%) |
| `MelvorBase:GoldOre` | 金矿石 | Ore | 38 | 20 | 1.5 | 18.0% | 8.3 | 金矿石 | 晶洞石 (0.25%) |
| `MelvorBase:AttunedEssence` | 协调精华 | Essence | 42 | 13 | 1.5 | 20.0% | 7.5 | 协调精华 |  |
| `MelvorBase:AdamantiteOre` | 精金矿石 | Ore | 45 | 34 | 1.5 | 12.5% | 12.0 | 精金矿石 | 晶洞石 (0.25%) |
| `MelvorBase:Ruby` | 红宝石矿脉 | Gem | 47 | 92 | 1.5 | 5.0% | 30.0 | 未加工的红宝石 |  |
| `MelvorBase:GoldenFallenStar` | 黄金坠星 | Ore | 50 | 24 | 1.5 | 20.0% | 7.5 | 金色星尘 |  |
| `MelvorBase:RuniteOre` | 符文矿石 | Ore | 55 | 50 | 1.5 | 10.0% | 15.0 | 符文矿石 | 晶洞石 (0.25%) |
| `MelvorBase:IcyDoorway` | 寒冰之门 | Quests | 62 | 200 | 1.5 | 1.0% | 150.0 | 石头 |  |
| `MelvorBase:Emerald` | 绿宝石矿脉 | Gem | 65 | 153 | 1.5 | 4.0% | 37.5 | 未加工的绿宝石 |  |
| `MelvorBase:DawnsteelOre` | 黎明钢矿石 | Ore | 70 | 62 | 1.5 | 9.0% | 16.7 | 黎明钢矿石 | 晶洞石 (0.25%) |
| `MelvorBase:MeteoriteOre` | 陨石矿石 | Ore | 75 | 64 | 1.5 | 8.0% | 18.8 | 陨石矿石 | 灼烧晶洞 (0.25%) |
| `MelvorBase:DenseCoal` | 密集煤矿 | Ore | 80 | 49 | 1.5 | 24.0% | 6.2 | 3× 煤炭 |  |
| `MelvorBase:PureEssence` | 纯净精华 | Essence | 80 | 29 | 1.5 | 20.0% | 7.5 | 2× 纯净精华 |  |
| `MelvorBase:DragoniteOre` | 龙岩矿石 | Ore | 85 | 93 | 1.5 | 7.0% | 21.4 | 龙岩矿石 | 晶洞石 (0.25%) |
| `MelvorBase:Diamond` | 钻石矿脉 | Gem | 90 | 210 | 1.5 | 3.0% | 50.0 | 未加工的钻石 |  |
| `MelvorBase:Jadestone` | 翡翠矿脉 | Gem | 97 | 333 | 1.5 | 2.0% | 75.0 | 未加工的翡翠 |  |
