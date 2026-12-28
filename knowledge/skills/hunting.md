# 狩猎（Hunting）

> 实体 ID：`MelvorBase:Hunting` | 组件：`Action` | 猎物：44 | 狩猎地：12 | 陷阱：29 | 物种变体：71
> 操控提示：选择/切换陷阱请用 `hunting_select_trap`（或在 `start_action` 中传 `trap` / `trapless` / `use_bait` / `auto_swap`）；查询可用陷阱与当前选择请用 `list_available_actions('Hunting')`。

## 狩猎区域（Hunting Locations）

| ID | 名称 | 勘察间隔(s) | 勘察经验 | 洞察率 | 需求 |
|---|---|---|---|---|---|
| `MelvorBase:QuestSaltInTheWind` | 任务 - 风中的沙 | 10.0 | 0 | 0% |  |
| `MelvorBase:Quests` | 任务 | 4.0 | 0 | 0% |  |
| `MelvorBase:Bushlands` | 灌木地 | 4.0 | 2 | 0.5% |  |
| `MelvorBase:Woodlands` | 林地 | 4.0 | 1 | 0.5% |  |
| `MelvorBase:Swamps` | 沼泽 | 4.0 | 2 | 0.5% |  |
| `MelvorBase:Thicket` | 灌木丛 | 4.0 | 3 | 0.5% |  |
| `MelvorBase:Steppes` | 草原 | 4.0 | 4 | 0.5% |  |
| `MelvorBase:Plains` | 平原 | 4.0 | 5 | 0.5% |  |
| `MelvorBase:Mire` | 泥沼 | 4.0 | 6 | 0.5% |  |
| `MelvorBase:Highlands` | 高地 | 4.0 | 7 | 0.5% |  |
| `MelvorBase:ToragGrounds` | 托拉格栖息地 | 4.0 | 9 | 0.5% | 完成灵巧赛道 托拉格栖息地小径 50 次 |
| `MelvorBase:MoonlitHills` | 月光山丘 | 4.0 | 8 | 0.5% | 狩猎 Lv.83, 星象学观测 塞迪尔的月光丘陵 1 次 |

## 猎物（Hunting Animals）

| ID | 名称 | 区域 | 等级 | 经验 | 工具 / 陷阱 / 诱饵 | 追踪/捕陷阱率 | 无陷阱 | 产物 |
|---|---|---|---|---|---|---|---|---|
| `MelvorBase:WildChicken` | 野鸡 | Bushlands | 1 | 80 | TrackingStick / Snare / 种子诱饵 | 50% / 40% | ✓ | 9× 生鸡肉, 15× 羽毛, 骨头 |
| `MelvorBase:WildCow` | 野生奶牛 | Bushlands | 5 | 108 | TrackingStick / Snare / 种子诱饵 | 50% / 40% | ✓ | 6× 牛皮, 13× 生牛肉, 骨头 |
| `MelvorBase:GreentailBird` | 绿尾鸟 | Bushlands | 10 | 118 | Binoculars / SmallBirdCatcher / 种子诱饵 | 50% / 40% |  | 16× 羽毛, 潘利尔草种子 (20%), 酸模草种子 (20%) |
| `MelvorBase:BushlandRabbit` | 灌木地兔 | Bushlands | 15 | 194 | TrackingStick / Snare / 素食诱饵 | 50% / 40% | ✓ | 5× 兔毛, 2× 兔肉, 2× 兔脚 (25%), 骨头 |
| `MelvorBase:GreenButterfly` | 绿蝴蝶 | Woodlands | 20 | 175 | / ButterflyKit / 甜树皮诱饵 | 50% / 40% | ✓ | 瓶中绿蝶 |
| `MelvorBase:ThornbackLizard` | 棘背蜥蜴 | Woodlands | 23 | 231 | TrackingStick / Net / 素食诱饵 | 50% / 40% | ✓ | 10× 棘背蜥蜴的尖刺, 2× 骨头 |
| `MelvorBase:BluetailBird` | 蓝尾鸟 | Woodlands | 25 | 211 | Binoculars / SmallBirdCatcher / 种子诱饵 | 50% / 40% |  | 23× 羽毛, 曼塔里姆草种子 (20%) |
| `MelvorBase:ScampToad` | 蹦跳蟾蜍 | Swamps | 27 | 162 | TrackingStick / Net / 基础诱饵 | 50% / 40% | ✓ | 3× 蹦跳蟾蜍皮 |
| `MelvorBase:WildBoar` | 野猪 | Woodlands | 33 | 395 | AnimalWhistle / Snare / 素食诱饵 | 50% / 40% | ✓ | 5× 生肉, 2× 骨头 |
| `MelvorBase:PrisonerWagon` | 囚犯马车 | QuestSaltInTheWind | 35 | 500 | Binoculars / Snare / | 50% / 40% | ✓ | 普通原木 |
| `MelvorBase:SwampSnake` | 沼泽蛇 | Swamps | 36 | 333 | TrackingStick / Net / 基础诱饵 | 50% / 40% | ✓ | 5× 沼泽蛇皮, 12× 蛇牙 (50%) |
| `MelvorBase:YellowtailBird` | 黄尾鸟 | Swamps | 40 | 445 | Binoculars / SmallBirdCatcher / 种子诱饵 | 50% / 40% |  | 45× 羽毛, 诺梅尔草种子 (20%) |
| `MelvorBase:StonehopperWhelp` | 幼年石跳兽 | Quests | 42 | 500 | TrackingStick / WeightedRockNet / | 50% / 40% |  | 普通原木 |
| `MelvorBase:SteppesRabbit` | 草原兔 | Steppes | 42 | 453 | TrackingStick / Snare / 素食诱饵 | 50% / 40% | ✓ | 4× 兔毛, 2× 兔肉, 2× 兔脚 (50%), 骨头 |
| `MelvorBase:ToxicButterfly` | 毒蝶 | Quests | 45 | 500 | / ButterflyKit / | 50% / 40% |  | 瓶中毒蝶 |
| `MelvorBase:GreenToad` | 绿蟾蜍 | Swamps | 45 | 605 | TrackingStick / Net / 基础诱饵 | 50% / 40% | ✓ | 10× 绿色蟾蜍皮 |
| `MelvorBase:GiantSpider` | 巨型蜘蛛 | Thicket | 46 | 295 | TrackingStick / PitfallTrap / 肉诱饵 | 50% / 40% |  | 6× 蛛丝, 19× 巢虫卵 (30%) |
| `MelvorBase:WildElk` | 野生麋鹿 | Steppes | 47 | 438 | AnimalWhistle / Snare / 素食诱饵 | 50% / 40% | ✓ | 9× 马鹿角, 4× 马鹿皮, 2× 骨头 |
| `MelvorBase:WildWolf` | 野狼 | Steppes | 51 | 610 | AnimalWhistle / Snare / 肉诱饵 | 50% / 40% | ✓ | 18× 狼牙 (50%), 13× 狼毛, 3× 骨头 |
| `MelvorBase:Harpy` | 鹰身女妖 | Steppes | 53 | 798 | Binoculars / LargeBirdNet / 肉诱饵 | 50% / 40% |  | 58× 鹰身女妖的羽毛, 大型骨头, 斯波里尔草种子 (20%) |
| `MelvorBase:SkullButterfly` | 骷髅蝶 | Thicket | 55 | 661 | / ButterflyKit / 甜树皮诱饵 | 50% / 40% | ✓ | 瓶中骷髅蝶 |
| `MelvorBase:BlacktailBird` | 黑尾鸟 | Thicket | 57 | 694 | Binoculars / SmallBirdCatcher / 种子诱饵 | 50% / 40% |  | 50× 羽毛, 奥克西利姆草种子 (20%) |
| `MelvorBase:BlackFangSpider` | 漆黑獠牙蜘蛛 | Thicket | 59 | 866 | TrackingStick / PitfallTrap / 肉诱饵 | 50% / 40% |  | 19× 蛛丝, 21× 漆黑獠牙 (50%) |
| `MelvorBase:Vulture` | 秃鹫 | Plains | 62 | 681 | Binoculars / LargeBirdNet / 肉诱饵 | 50% / 40% |  | 38× 秃鹫羽毛, 2× 骨头 |
| `MelvorBase:StripedHyena` | 条纹鬣狗 | Plains | 65 | 821 | AnimalWhistle / PitfallTrap / 肉诱饵 | 50% / 40% |  | 8× 条纹鬣狗皮, 3× 骨头 |
| `MelvorBase:GhostlyButterfly` | 幽灵蝶 | Mire | 67 | 1076 | / ButterflyKit / 甜树皮诱饵 | 50% / 40% | ✓ | 瓶中幽灵蝶 |
| `MelvorBase:Wildebeast` | 野兽 | Plains | 71 | 938 | TrackingStick / PitfallTrap / 肉诱饵 | 50% / 40% |  | 15× 野兽角, 大型骨头 |
| `MelvorBase:Phantom` | 魅影 | Mire | 73 | 805 | SpiritLantern / SpiritBox / 骨粉诱饵 | 50% / 40% |  | 9× 魅影面纱, 2× 魔法尘 |
| `MelvorBase:Raptor` | 猛禽 | Highlands | 75 | 615 | Binoculars / LargeBirdNet / 肉诱饵 | 50% / 40% |  | 19× 猛禽利爪 (75%), 拉克斯草种子 (20%), 2× 骨头 |
| `MelvorBase:BloodHawk` | 血鹰 | Highlands | 78 | 843 | Binoculars / LargeBirdNet / 肉诱饵 | 50% / 40% |  | 19× 血鹰利爪 (75%), 27× 血鹰尖刺 (75%), 拉克斯草种子 (20%), 2× 骨头 |
| `MelvorBase:Spirit` | 精魂 | Mire | 80 | 975 | SpiritLantern / SpiritBox / 骨粉诱饵 | 50% / 40% |  | 9× 灵魂绞线, 2× 魔法尘 |
| `MelvorBase:WildCaribou` | 野生驯鹿 | Plains | 80 | 1168 | TrackingStick / Snare / 素食诱饵 | 50% / 40% | ✓ | 9× 驯鹿皮, 2× 大型骨头, 8× 驯鹿角 |
| `MelvorBase:GiantEagle` | 巨鹰 | Highlands | 81 | 1244 | Binoculars / LargeBirdNet / 肉诱饵 | 50% / 40% |  | 60× 巨鹰羽毛, 巨型骨头 |
| `MelvorBase:CrescentButterfly` | 新月蝶 | MoonlitHills | 83 | 1175 | / ButterflyKit / 甜树皮诱饵 | 50% / 40% | ✓ | 瓶中新月蝶 |
| `MelvorBase:ScabjawBeast` | 疤颚兽 | Plains | 83 | 1502 | TrackingStick / PitfallTrap / 肉诱饵 | 50% / 40% |  | 15× 疤颚兽角, 巨型骨头 |
| `MelvorBase:Spectre` | 幽灵 | Mire | 85 | 1359 | SpiritLantern / SpiritBox / 骨粉诱饵 | 50% / 40% |  | 8× 幽灵虚无质, 2× 魔法尘 |
| `MelvorBase:NightRaven` | 夜渡鸦 | MoonlitHills | 86 | 1013 | Binoculars / SmallBirdCatcher / 种子诱饵 | 50% / 40% |  | 2× 夜芦种子 (50%), 巴伦托尔草种子 (50%) |
| `MelvorBase:Griffin` | 狮鹫 | Highlands | 87 | 1749 | Binoculars / LargeBirdNet / 肉诱饵 | 50% / 40% |  | 65× 狮鹫羽毛, 33× 狮鹫利爪 (75%), 2× 生狮鹫肉排, 2× 巨型骨头 |
| `MelvorBase:BelraTorag` | 贝尔拉·托拉格 | ToragGrounds | 90 | 990 | TrackingStick / ToragTrap / 发光诱饵 | 50% / 40% |  | 8× 托拉格皮, 贝尔拉结晶 (0.3%), 2× 巨型骨头, 巴伦托尔草种子 (20%) |
| `MelvorBase:GarTorag` | 加尔·托拉格 | ToragGrounds | 92 | 1262 | TrackingStick / ToragTrap / 发光诱饵 | 50% / 40% |  | 10× 托拉格皮, 加尔·托拉格核心 (0.1%), 2× 巨型骨头, 巴伦托尔草种子 (20%) |
| `MelvorBase:MoonscaleGecko` | 月鳞壁虎 | MoonlitHills | 92 | 958 | TrackingStick / Net / 素食诱饵 | 50% / 40% |  | 10× 月鳞 |
| `MelvorBase:FinTorag` | 芬·托拉格 | ToragGrounds | 94 | 1272 | TrackingStick / ToragTrap / 发光诱饵 | 50% / 40% |  | 10× 托拉格皮, 芬·托拉格核心 (0.1%), 2× 巨型骨头, 巴伦托尔草种子 (20%) |
| `MelvorBase:ShadowFox` | 暗影狐 | MoonlitHills | 96 | 1456 | AnimalWhistle / Snare / 肉诱饵 | 50% / 40% |  | 8× 暗影狐毛, 2× 骨头 |
| `MelvorBase:CulTorag` | 库尔·托拉格 | ToragGrounds | 97 | 1351 | TrackingStick / ToragTrap / 发光诱饵 | 50% / 40% |  | 10× 托拉格皮, 库尔·托拉格核心 (0.1%), 2× 巨型骨头, 巴伦托尔草种子 (20%) |

## 陷阱（Hunting Traps）

| 陷阱物品 ID | 名称 | 陷阱类型 (TrapType) | 成功加成 | 失败保底加成 |
|---|---|---|---|---|
| `MelvorBase:BasicSnare` | 基础圈套陷阱 | `Snare` |  | Hunting.FlatTrappingSuccessChance +2.0% |
| `MelvorBase:ReinforcedSnare` | 加固圈套陷阱 | `Snare` | Hunting.PreservationChance +20.0%, Hunting.FlatTrappingSuccessChance +5.0% | Hunting.FlatTrappingSuccessChance +5.0% |
| `MelvorBase:FortifiedSnare` | 强化圈套陷阱 | `Snare` | Hunting.PreservationChance +40.0%, Hunting.FlatTrappingSuccessChance +10.0% | Hunting.FlatTrappingSuccessChance +10.0% |
| `MelvorBase:BasicSmallBirdCatcher` | 基础小型捕鸟用具 | `SmallBirdCatcher` |  | Hunting.FlatTrappingSuccessChance +2.0% |
| `MelvorBase:ReinforcedSmallBirdCatcher` | 加固小型捕鸟用具 | `SmallBirdCatcher` | Hunting.PreservationChance +20.0%, Hunting.FlatTrappingSuccessChance +5.0% | Hunting.FlatTrappingSuccessChance +5.0% |
| `MelvorBase:FortifiedSmallBirdCatcher` | 强化小型捕鸟用具 | `SmallBirdCatcher` | Hunting.PreservationChance +40.0%, Hunting.FlatTrappingSuccessChance +10.0% | Hunting.FlatTrappingSuccessChance +10.0% |
| `MelvorBase:BasicNet` | 基础网 | `Net` |  | Hunting.FlatTrappingSuccessChance +2.0% |
| `MelvorBase:ReinforcedNet` | 加固网 | `Net` | Hunting.PreservationChance +20.0%, Hunting.FlatTrappingSuccessChance +5.0% | Hunting.FlatTrappingSuccessChance +5.0% |
| `MelvorBase:FortifiedNet` | 强化网 | `Net` | Hunting.PreservationChance +40.0%, Hunting.FlatTrappingSuccessChance +10.0% | Hunting.FlatTrappingSuccessChance +10.0% |
| `MelvorBase:BasicLargeBirdNet` | 基础大型捕鸟用具 | `LargeBirdNet` |  | Hunting.FlatTrappingSuccessChance +2.0% |
| `MelvorBase:ReinforcedLargeBirdNet` | 加固大型捕鸟用具 | `LargeBirdNet` | Hunting.PreservationChance +20.0%, Hunting.FlatTrappingSuccessChance +5.0% | Hunting.FlatTrappingSuccessChance +5.0% |
| `MelvorBase:FortifiedLargeBirdNet` | 强化大型捕鸟用具 | `LargeBirdNet` | Hunting.PreservationChance +40.0%, Hunting.FlatTrappingSuccessChance +10.0% | Hunting.FlatTrappingSuccessChance +10.0% |
| `MelvorBase:BasicPitfallTrap` | 基础陷阱坑 | `PitfallTrap` |  | Hunting.FlatTrappingSuccessChance +2.0% |
| `MelvorBase:ReinforcedPitfallTrap` | 加固陷阱坑 | `PitfallTrap` | Hunting.PreservationChance +20.0%, Hunting.FlatTrappingSuccessChance +5.0% | Hunting.FlatTrappingSuccessChance +5.0% |
| `MelvorBase:FortifiedPitfallTrap` | 强化陷阱坑 | `PitfallTrap` | Hunting.PreservationChance +40.0%, Hunting.FlatTrappingSuccessChance +10.0% | Hunting.FlatTrappingSuccessChance +10.0% |
| `MelvorBase:BasicButterflyKit` | 基础捕蝶套组 | `ButterflyKit` |  | Hunting.FlatTrappingSuccessChance +2.0% |
| `MelvorBase:ReinforcedButterflyKit` | 加固捕蝶套组 | `ButterflyKit` | Hunting.PreservationChance +20.0%, Hunting.FlatTrappingSuccessChance +5.0% | Hunting.FlatTrappingSuccessChance +5.0% |
| `MelvorBase:FortifiedButterflyKit` | 强化捕蝶套组 | `ButterflyKit` | Hunting.PreservationChance +40.0%, Hunting.FlatTrappingSuccessChance +10.0% | Hunting.FlatTrappingSuccessChance +10.0% |
| `MelvorBase:BasicSpiritBox` | 基础灵魂箱子 | `SpiritBox` |  | Hunting.FlatTrappingSuccessChance +2.0% |
| `MelvorBase:ReinforcedSpiritBox` | 加固灵魂箱子 | `SpiritBox` | Hunting.PreservationChance +20.0%, Hunting.FlatTrappingSuccessChance +5.0% | Hunting.FlatTrappingSuccessChance +5.0% |
| `MelvorBase:FortifiedSpiritBox` | 强化灵魂箱子 | `SpiritBox` | Hunting.PreservationChance +40.0%, Hunting.FlatTrappingSuccessChance +10.0% | Hunting.FlatTrappingSuccessChance +10.0% |
| `MelvorBase:ToragTrap` | 托拉格陷阱 | `ToragTrap` |  |  |
| `MelvorBase:BasicToragTrap` | 基础托拉格陷阱 | `ToragTrap` |  | Hunting.FlatTrappingSuccessChance +2.0% |
| `MelvorBase:ReinforcedToragTrap` | 加固托拉格陷阱 | `ToragTrap` | Hunting.PreservationChance +20.0%, Hunting.FlatTrappingSuccessChance +5.0% | Hunting.FlatTrappingSuccessChance +5.0% |
| `MelvorBase:FortifiedToragTrap` | 强化托拉格陷阱 | `ToragTrap` | Hunting.PreservationChance +40.0%, Hunting.FlatTrappingSuccessChance +10.0% | Hunting.FlatTrappingSuccessChance +10.0% |
| `MelvorBase:IronsteelPitfallTrap` | 钢铁陷阱坑 | `PitfallTrap` | Hunting.PreservationChance +20.0%, Hunting.FlatTrappingSuccessChance +7.0% | Hunting.FlatTrappingSuccessChance +3.0% |
| `MelvorBase:DragonruneSnare` | 龙符文圈套陷阱 | `Snare` | Hunting.PreservationChance +42.0%, Hunting.FlatTrappingSuccessChance +13.0% | Hunting.FlatTrappingSuccessChance +8.0% |
| `MelvorBase:BlackSpiritBox` | 黑暗灵魂箱子 | `SpiritBox` | Hunting.PreservationChance +20.0%, Hunting.FlatTrappingSuccessChance +8.0%, Hunting.DoublingChance +6.0% | Hunting.FlatTrappingSuccessChance +3.0%, Hunting.DoublingChance -1.0% |
| `MelvorBase:WeightedRockNet` | 配重石网 | `WeightedRockNet` | Hunting.PreservationChance +20.0%, Hunting.FlatTrappingSuccessChance +5.0% | Hunting.FlatTrappingSuccessChance +5.0% |

## 稀有/特殊物种与收集品（Hunting Species）

| ID | 名称 | 额外掉落 / 收集品 | 需求 |
|---|---|---|---|
| `MelvorBase:GoldenChicken` | 金鸡 | 金蛋（收藏品） (20%) |  |
| `MelvorBase:FrostfeatherChicken` | 霜羽鸡 |  |  |
| `MelvorBase:AshcrestChicken` | 灰烬冠鸡 |  |  |
| `MelvorBase:ChoccyCow` | 巧克力奶牛 | 巧克力牛奶（收藏品） (20%) |  |
| `MelvorBase:BloodhornCow` | 血角奶牛 |  |  |
| `MelvorBase:StormbackCow` | 风暴背奶牛 |  |  |
| `MelvorBase:EmeraldwingGreentail` | 翡翠翼绿尾鸟 | 宝石绿尾鸟羽毛（收藏品） (20%) |  |
| `MelvorBase:JadeflareGreentail` | 翠焰绿尾鸟 |  |  |
| `MelvorBase:BramblebackRabbit` | 荆棘背兔 |  |  |
| `MelvorBase:GreatBurrower` | 巨型掘穴兽 |  |  |
| `MelvorBase:ObsidianThornback` | 黑曜石棘背蜥 | 黑曜石蜥蜴尖刺（收藏品） (20%) |  |
| `MelvorBase:EmeraldButterfly` | 翡翠蝶 | 绿宝石蝴蝶翅膀（收藏品） (20%) |  |
| `MelvorBase:SapphirewingBluetail` | 蓝宝石翼蓝尾鸟 | 宝石蓝尾鸟羽毛（收藏品） (20%) |  |
| `MelvorBase:StormtailBluetail` | 风暴尾蓝尾鸟 |  |  |
| `MelvorBase:FrosttailBluetail` | 霜尾蓝尾鸟 |  |  |
| `MelvorBase:IrontuskBoar` | 铁牙野猪 | 铁猪獠牙（收藏品） (20%) |  |
| `MelvorBase:Blinktoad` | 闪现蟾蜍 |  |  |
| `MelvorBase:VenomScamp` | 毒液蹦跳蟾蜍 |  |  |
| `MelvorBase:VenomveilSnake` | 毒雾蛇 |  |  |
| `MelvorBase:TopazwingYellowtail` | 黄宝石翼黄尾鸟 | 宝石黄尾鸟羽毛（收藏品） (20%) |  |
| `MelvorBase:Dreamtail` | 梦尾兽 | 梦叶 | QuestStep:倒霉的占卜师#0, QuestStep:倒霉的占卜师#1 |
| `MelvorBase:GlowbellyToad` | 荧腹蟾蜍 |  |  |
| `MelvorBase:GravewingMonarch` | 墓翼帝王蝶 |  |  |
| `MelvorBase:EmberfangSpider` | 炎牙蜘蛛 | 火牙（收藏品） (20%) |  |
| `MelvorBase:BoneweaverSpider` | 织骨蛛 |  |  |
| `MelvorBase:OnyxBlacktailBird` | 玛瑙黑尾鸟 | 玛瑙黑尾鸟羽毛（收藏品） (20%) |  |
| `MelvorBase:VoidtailBird` | 虚空尾鸟 |  |  |
| `MelvorBase:AbyssalFangSpider` | 深渊獠牙蛛 | 深渊蜘蛛獠牙（收藏品） (20%) |  |
| `MelvorBase:BloodFangSpider` | 鲜血獠牙蛛 |  |  |
| `MelvorBase:StarhornElk` | 星角麋鹿 | 精灵鹿角（收藏品） (20%) |  |
| `MelvorBase:TameElk` | 温顺麋鹿 |  |  |
| `MelvorBase:FrostmaneElk` | 霜鬃麋鹿 |  |  |
| `MelvorBase:DustcloakRabbit` | 披尘兔 |  |  |
| `MelvorBase:SteppeAlpha` | 草原首领 | 大草原首领战利品（收藏品） (20%) |  |
| `MelvorBase:DireAlphaWolf` | 恐狼首领 | 恐狼首领战利品（收藏品） (20%) |  |
| `MelvorBase:NightfangWolf` | 暗夜獠牙狼 |  |  |
| `MelvorBase:AshfurWolf` | 灰烬毛狼 |  |  |
| `MelvorBase:CrimsonHarpy` | 绯红鹰身女妖 |  |  |
| `MelvorBase:StormtalonHarpy` | 风暴爪鹰身女妖 |  |  |
| `MelvorBase:AshfeatherVulture` | 灰羽秃鹫 | 灰烬之羽（收藏品） (20%) |  |
| `MelvorBase:PlaguewingVulture` | 瘟翼秃鹫 |  |  |
| `MelvorBase:SandstalkerHyena` | 沙地潜行鬣狗 |  |  |
| `MelvorBase:NightstripeAlpha` | 夜纹首领 | 夜纹首领战利品（收藏品） (20%) |  |
| `MelvorBase:IronjawBeast` | 铁颚兽 | 铁颚兽角（收藏品） (20%) |  |
| `MelvorBase:StormhornWildebeast` | 风暴角野兽 |  |  |
| `MelvorBase:BloodmaneBeast` | 血鬃兽 | 血红兽角（收藏品） (20%) |  |
| `MelvorBase:GraveglowButterfly` | 墓光蝶 | 墓光翅膀（收藏品） (20%) |  |
| `MelvorBase:CrimsonPhantom` | 绯红魅影 |  |  |
| `MelvorBase:AirSpirit` | 大气之灵 | 大气绞线（收藏品） (20%) |  |
| `MelvorBase:WaterSpirit` | 水域之灵 | 流水绞线（收藏品） (20%) |  |
| `MelvorBase:EarthSpirit` | 大地之灵 | 大地绞线（收藏品） (20%) |  |
| `MelvorBase:FireSpirit` | 火焰之灵 | 灵魂绞线（收藏品） (20%) |  |
| `MelvorBase:Graveshade` | 墓影 |  |  |
| `MelvorBase:PrimevalRaptor` | 远古猛禽 | 远古猛禽战利品（收藏品） (20%) |  |
| `MelvorBase:BloodclawRaptor` | 血爪猛禽 |  |  |
| `MelvorBase:AshwingBloodHawk` | 灰翼血鹰 | 灰翼鹰战利品（收藏品） (20%) |  |
| `MelvorBase:NightscarHawk` | 夜痕鹰 |  |  |
| `MelvorBase:SkySovereignEagle` | 苍穹鹰王 |  |  |
| `MelvorBase:SunpiercerEagle` | 穿日鹰 |  |  |
| `MelvorBase:AncientGriffin` | 远古狮鹫 | 远古狮鹫战利品（收藏品） (20%) |  |
| `MelvorBase:GoldmaneGriffin` | 金鬃狮鹫 |  |  |
| `MelvorBase:AlphaGarTorag` | 首领加尔·托拉格 | 加尔·托拉格首领战利品（收藏品） (20%) |  |
| `MelvorBase:AlphaFinTorag` | 首领芬·托拉格 | 芬·托拉格首领战利品（收藏品） (20%) |  |
| `MelvorBase:AlphaCulTorgag` | 首领库尔·托拉格 | 库尔·托拉格首领战利品（收藏品） (20%) |  |
| `MelvorBase:AlphaBelraTorag` | 首领贝尔拉·托拉格 | 贝尔拉·托拉格首领战利品（收藏品） (20%) |  |
| `MelvorBase:FrostcrownCaribou` | 霜冠驯鹿 | 霜冻鹿王角（收藏品） (20%) |  |
| `MelvorBase:TameCaribou` | 温顺驯鹿 |  |  |
| `MelvorBase:MoonglowCrescentButterfly` | 月辉新月蝶 | 瓶中闪光新月蝶（收藏品） (20%) |  |
| `MelvorBase:WhiteRaven` | 白渡鸦 | 白乌鸦羽毛（收藏品） (20%) |  |
| `MelvorBase:SilverscaleGecko` | 银鳞壁虎 | 银鳞（收藏品） (20%) |  |
| `MelvorBase:TwilightFox` | 暮光狐 | 暮色狐尾巴（收藏品） (20%) |  |
