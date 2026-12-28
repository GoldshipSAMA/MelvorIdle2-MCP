# 战斗 / 魔法 / 祝祭 / 屠杀者（战斗体系）

> 实体 ID：`MelvorBase:Combat` | 区域：64 | 地下城：14 | 敌人：192 | 法术：48 | 附魔：32 | 祝祭：41 | 被动：51 | 屠杀者大师：10

## 战斗三角与元素克制（Combat Triangle & Elemental Bonuses）

| 关系 | 类型 | 加成 |
|---|---|---|
| 近战 vs. 远程 | Triangle | Combat.MaxHitCombatTriangle +0.1, Combat.ResistanceCombatTriangle +0.15 |
| 远程 vs. 近战 | Triangle | Combat.MaxHitCombatTriangle -0.1, Combat.ResistanceCombatTriangle -0.15 |
| 远程 vs. 魔法 | Triangle | Combat.MaxHitCombatTriangle +0.1, Combat.ResistanceCombatTriangle +0.15 |
| 魔法 vs. 远程 | Triangle | Combat.MaxHitCombatTriangle -0.1, Combat.ResistanceCombatTriangle -0.15 |
| 魔法 vs. 近战 | Triangle | Combat.MaxHitCombatTriangle +0.1, Combat.ResistanceCombatTriangle +0.15 |
| 近战 vs. 魔法 | Triangle | Combat.MaxHitCombatTriangle -0.1, Combat.ResistanceCombatTriangle -0.15 |
| 大气 vs. 大地 | Element | Combat.PercentMaxHit +15.0% |
| 大气 vs. 火焰 | Element | Combat.PercentMaxHit -15.0% |
| 水域 vs. 火焰 | Element | Combat.PercentMaxHit +15.0% |
| 水域 vs. 大地 | Element | Combat.PercentMaxHit -15.0% |
| 大地 vs. 水域 | Element | Combat.PercentMaxHit +15.0% |
| 大地 vs. 大气 | Element | Combat.PercentMaxHit -15.0% |
| 火焰 vs. 大气 | Element | Combat.PercentMaxHit +15.0% |
| 火焰 vs. 水域 | Element | Combat.PercentMaxHit -15.0% |

## 战斗区域（Combat Areas）

| ID | 名称 | 分类 | 难度 | 黑暗度 | 敌人列表 | 解锁要求 |
|---|---|---|---|---|---|---|
| `MelvorBase:GolbinForest` | 哥布林森林 | CombatAreas | Easy |  | 哥布林 (`Golbin`), 哥布林侦察员 (`GolbinScout`), 哥布林灵术师 (`MindGolbin`), 哥布林伏击手 (`GolbinAmbusher`), 大哥布林 (`Hobgolbin`) |  |
| `MelvorBase:CorruptedFarmlands` | 腐化农田 | CombatAreas | Easy |  | 邪恶植物 (`EvilPlant`), 巨型鸡 (`GiantChicken`), 魔法奶牛 (`MagicCow`), 稻草人 (`Scarecrow`), 南瓜灯怪 (`JackOLantern`) |  |
| `MelvorBase:TideclawShores` | 潮爪海岸 | CombatAreas | Easy |  |  |  |
| `MelvorBase:SaltwindBay` | 盐风湾 | CombatAreas | Easy |  |  |  |
| `MelvorBase:GreenMangroves` | 苍绿红树林 | CombatAreas | Intermediate |  | 红树林水黾 (`MangroveStrider`), 虫群 (`BugSwarm`), 匍匐藤蔓 (`CreeperVines`), 红树林毛毛虫 (`MangroveCaterpillar`), 红树林螳螂 (`MangroveMantis`) |  |
| `MelvorBase:MistyWetlands` | 迷雾湿地 | CombatAreas | Easy |  |  |  |
| `MelvorBase:MistyThicket` | 迷雾丛林 | CombatAreas | Intermediate |  | 树人 (`Treant`), 鬼火 (`WillOWisp`), 橡树人 (`OakTreant`), 灵鹿 (`SpiritStag`), 柳树人 (`WillowTreant`) | 伐木 Lv.35 |
| `MelvorBase:HauntedGraveyard` | 灵异墓地 | CombatAreas | Easy |  |  |  |
| `MelvorBase:ForsakenHollow` | 遗忘空谷（地牢） | CombatAreas | Easy |  |  |  |
| `MelvorBase:ToweringDivide` | 擎天裂谷 | CombatAreas | Advanced |  | 狼 (`Wolf`), 鹰身女妖 (`Harpy`), 恐狼 (`DireWolf`), 岩石元素 (`StoneElemental`), 凶暴恐狼 (`SavageDireWolf`) |  |
| `MelvorBase:ValleyOfWhispers` | 低语山谷 | CombatAreas | Easy |  |  |  |
| `MelvorBase:AridDrylands` | 干枯旱地 | CombatAreas | Easy |  |  |  |
| `MelvorBase:WellspringCavern` | 涌泉洞穴（地牢） | CombatAreas | Easy |  |  |  |
| `MelvorBase:ToweringCliffs` | 巍峨峭壁 | CombatAreas | Easy |  |  |  |
| `MelvorBase:RockyCanyon` | 岩石峡谷 | CombatAreas | Easy |  |  |  |
| `MelvorBase:DrearyBarrens` | 沉郁荒地 | DarkAreas | Elite | 76 | 吸血鬼 (`Vampire`), 夜翼兽 (`Nightwing`), 黑暗巫师 (`DarkWizard`), 恐棘远射手 (`Dreadspine`), 上古吸血鬼 (`ElderVampire`) | Shop:银制屠杀者许可证 |
| `MelvorBase:DarkCoast` | 黑暗海岸（地牢） | CombatAreas | Easy |  |  |  |
| `MelvorBase:ShipwreckExpanse` | 沉船荒海 | CombatAreas | Easy |  |  |  |
| `MelvorBase:ShipwreckIsles` | 沉船群岛 | CombatAreas | Elite |  | 沉渊船员 (`DrownedCrewman`), 沉渊步枪手 (`DrownedRifleman`), 沉渊附身者 (`DrownedPossessor`), 沉渊军需官 (`DrownedQuartermaster`), 沉渊海盗船长 (`DrownedPirateCaptain`) | 通关 5× 鲜血圣所 |
| `MelvorBase:SwellingTempest` | 涌潮风暴区 | CombatAreas | Easy |  |  |  |
| `MelvorBase:FrozenLands` | 封冻之地 | CombatAreas | Easy |  |  |  |
| `MelvorBase:SlimeForest` | 史莱姆森林 | SlayerZones | Easy |  | 绿史莱姆 (`GreenSlime`), 红史莱姆 (`RedSlime`), 蓝史莱姆 (`BlueSlime`), 黑史莱姆 (`BlackSlime`), 彩虹史莱姆 (`RainbowSlime`) |  |
| `MelvorBase:LizardVale` | 蜥蜴之谷 | SlayerZones | Easy |  |  |  |
| `MelvorBase:KelpGardens` | 海藻花园 | SlayerZones | Easy |  |  |  |
| `MelvorBase:StingingNest` | 刺痛之巢 | SlayerZones | Intermediate |  | 蜜蜂 (`Bee`), 巨型蜜蜂 (`GiantBee`), 巨型胡蜂 (`GiantHornet`), 暴怒黄蜂 (`AngryWasp`), 皇族蜜蜂 (`RoyalBee`) | 屠杀者 Lv.15 |
| `MelvorBase:ToxicBog` | 剧毒泥沼 | SlayerZones | Intermediate |  | 沼泽花妖 (`BogBloomer`), 食腐乌鸦 (`CarrionCrow`), 剧毒刃鱼 (`ToxicRazorfish`), 毒蛾 (`ToxicMoth`), 瘟疫之翼 (`Plaguewing`) | 屠杀者 Lv.25, Shop:铜制屠杀者许可证 |
| `MelvorBase:GreenMistSwamp` | 绿雾沼泽 | SlayerZones | Easy |  |  |  |
| `MelvorBase:Murkwoods` | 黑林 | DarkAreas | Intermediate | 36 | 黑林蜘蛛 (`MurkwoodSpider`), 黑林陷阱蛛 (`MurkwoodTrapper`), 黑林纺丝蛛 (`MurkwoodSpinner`), 黑林幼蛛 (`MurkwoodBroodlings`), 黑林织网蛛 (`MurkwoodWeaver`) | Shop:铜制屠杀者许可证 |
| `MelvorBase:Mausoleum` | 陵墓 | DarkAreas | Advanced | 54 | 岩石石像鬼 (`StoneGargoyle`), 幻影法球 (`PhantasmOrb`), 幻影骑士 (`PhantasmKnight`), 幻影灵射手 (`PhantasmWraith`), 幻影守卫 (`PhantasmGuardian`) | Shop:铜制屠杀者许可证 |
| `MelvorBase:DragonsPass` | 巨龙关口 | SlayerZones | Advanced |  | 龙蜥 (`Drake`), 亚龙 (`Wyvern`), 绿龙 (`GreenDragon`), 蓝龙 (`BlueDragon`), 红龙 (`RedDragon`) | 屠杀者 Lv.40, Shop:铜制屠杀者许可证 |
| `MelvorBase:CavernOfExperiments` | 经验洞穴（地牢） | SlayerZones | Easy |  |  |  |
| `MelvorBase:BlackstoneBasin` | 黑石盆地 | SlayerZones | Advanced |  | 毒气球 (`GasBall`), 黑石碾压兽 (`BlackstoneRoller`), 尖刺蛞蝓 (`SpikySlug`), 黑石射手 (`BlackstoneShooter`), 黑石魔像 (`BlackstoneGolem`) | 屠杀者 Lv.50, Shop:铜制屠杀者许可证 |
| `MelvorBase:DesertPlains` | 荒漠平原 | SlayerZones | Advanced |  | 沙漠蝎 (`SandScorpion`), 沙漠游牧者 (`SandNomad`), 沙漠游牧者捕猎者 (`SandNomadTrapper`), 沙漠游牧者战士 (`SandNomadWarrior`), 沙漠游牧者法师 (`SandNomadMage`) | 屠杀者 Lv.60, Shop:银制屠杀者许可证 |
| `MelvorBase:SeaOfSand` | 沙海 | SlayerZones | Advanced |  | 喷沙怪 (`SandSpitter`), 沙漠木乃伊 (`SandMummy`), 沙漠龙蜥 (`SandDrake`), 沙漠哨兵 (`SandSentinel`), 地龙幼崽 (`BabyWurm`) | 屠杀者 Lv.65, 灵巧 Lv.65, 灵巧技巧 平衡 Lv.25, Shop:银制屠杀者许可证 |
| `MelvorBase:GemstonePinnacles` | 宝石群峰 | SlayerZones | Elite |  | 上古亚龙 (`ElderWyvern`), 黑龙 (`BlackDragon`), 蓝宝石龙 (`SapphireDragon`), 红宝石龙 (`RubyDragon`), 绿宝石龙 (`EmeraldDragon`) | 屠杀者 Lv.85, 灵巧 Lv.85, 灵巧技巧 绳降 Lv.33, Shop:银制屠杀者许可证 |
| `MelvorBase:WindyPlains` | 多风平原 | SlayerZones | Elite |  | 风之游魂 (`WindDrifter`), 风元素 (`WindElemental`), 和风之灵 (`Zephyr`), 龙卷风元素 (`TornadicElemental`), 裂风龙蜥 (`WindRipperDrake`) | 屠杀者 Lv.75, Shop:银制屠杀者许可证 |
| `MelvorBase:Bloodlands` | 血色之地 | SlayerZones | Elite |  | 血妖精 (`BloodImp`), 血猎犬 (`BloodHound`), 鲜血收割者 (`BloodReaper`), 血魔 (`BloodFiend`), 鲜血召唤师 (`BloodSummoner`) | 屠杀者 Lv.90, Shop:金制屠杀者许可证 |
| `MelvorBase:SubmergedCavern` | 沉没洞穴（地牢） | CombatAreas | Easy |  |  |  |
| `MelvorBase:SunkenShipwreck` | 沉船遗迹 | SlayerZones | Easy |  |  |  |
| `MelvorBase:GlowingDepths` | 微光深海 | CombatAreas | Advanced |  | 发光水母 (`GlowingJellyfish`), 微光潜伏者 (`GlowingLurker`), 发光乌贼 (`Glowsquid`), 发光鳗鱼 (`GlowingEel`), 催眠发光乌贼 (`HypnoticGlowsquid`) | 灵巧 Lv.70, 灵巧技巧 躲避 Lv.25, 钓鱼 Lv.78 |
| `MelvorBase:DrownedAbyss` | 沉没深渊 | SlayerZones | AwHellNah |  | 沉渊者 (`DrownedOne`), 沉渊之躯 (`DrownedVessel`), 沉渊剥皮怪 (`DrownedFlayer`), 小克拉肯 (`Krakeling`), 沉渊主脑 (`DrownedOvermind`) | 屠杀者 Lv.95, Shop:金制屠杀者许可证 |
| `MelvorBase:StormsPassage` | 风暴海峡 | SlayerZones | Easy |  |  |  |
| `MelvorBase:CrystallineGlades` | 结晶林地 | SlayerZones | Easy |  |  |  |
| `MelvorBase:GlacialCaves` | 冰雪洞窟 | SlayerZones | Easy |  |  |  |
| `MelvorBase:FrozenRuins` | 冰封废墟 | SlayerZones | Easy |  |  |  |
| `MelvorBase:DracolithCaverns` | 龙纹岩洞穴 | DarkAreas | AwHellNah | 83 | 龙纹岩 (`Dracolith`), 龙纹岩地龙 (`DracolithWyrm`), 龙纹岩掠夺者 (`DracolithRavager`), 龙纹岩喷火 (`DracolithSpitfire`), 龙纹岩暴君 (`DracolithTyrant`) | 灵巧 Lv.95, 灵巧技巧 攀爬 Lv.40, Shop:金制屠杀者许可证 |
| `MelvorBase:StormValley` | 风暴山谷 | SlayerZones | Elite |  | 风暴猞猁 (`StormLynx`), 风暴獠牙 (`StormFang`), 风暴元素 (`StormElemental`), 风暴兽 (`StormBeast`), 风暴龙 (`StormDragon`) | 屠杀者 Lv.92, 灵巧 Lv.92, 灵巧技巧 跳跃 Lv.40, Shop:金制屠杀者许可证 |
| `MelvorBase:KelsarinWastes` | 凯尔萨林荒原 | SlayerZones | Elite |  | 凯尔萨林荒原居民 (`KelsarinWastelander`), 凯尔萨林游击兵 (`KelsarinSkirmisher`), 凯尔萨林猛击者 (`KelsarinMauler`), 凯尔萨林弓箭手 (`KelsarinArcher`), 凯尔萨林战斗法师 (`KelsarinWarmage`) | 屠杀者 Lv.94, 灵巧 Lv.94, 灵巧技巧 平衡 Lv.40, Shop:金制屠杀者许可证 |
| `MelvorBase:CrescentLake` | 月牙湖 | CombatAreas | Intermediate |  | 喷吐鱼 (`Spitterfish`), 旗鱼 (`Sailfish`), 暗夜獠牙鱼 (`NightfangFish`), 库尔鱼 (`Culfish`), 疫病托尔鱼 (`BlightedTorfish`) | 星象学 Lv.45, 星象学观测 艾丽丹的新月湖 1 次 |
| `MelvorBase:MoonscarredCrater` | 月痕陨坑 | SlayerZones | Advanced |  | 星蚀法师 (`StarblightedMage`), 星蚀战士 (`StarblightedWarrior`), 星蚀神射手 (`StarblightMarksman`), 望月者 (`Moongazer`), 伤痕魔像 (`ScarGolem`) | 屠杀者 Lv.80, Shop:银制屠杀者许可证, 星象学观测 维拉的月痕陨坑 1 次 |
| `MelvorBase:QuestPointyPreparation` | 第一幕 - 准备尖锐的武器 | Quests | Easy |  | 射箭靶 (`ArcheryTarget`) | QuestStep:准备尖锐的武器#1 |
| `MelvorBase:QuestTreeTrimming` | 第一幕 - 疯狂砍树 | Quests | Easy |  | 腐化树人 (`TaintedTreant`) |  |
| `MelvorBase:QuestInTheThickofIt` | 第一幕 - 陷入激战 | Quests | Easy |  | 幕后头目 (`Ringleader`) | QuestStep:陷入激战#2 |
| `MelvorBase:QuestBoarishBonfire` | 第一幕 - 生篝火烤野猪 | Quests | Easy |  | 暴怒野猪 (`EnragedBoar`) | QuestStep:生篝火烤野猪#2 |
| `MelvorBase:QuestRockyRumble` | 第一幕 - 乱石大混战 | Quests | Easy |  | 暴躁魔像 (`GrumpyGolem`) | QuestStep:乱石大混战#1 |
| `MelvorBase:QuestPathToMelvor` | 通往梅尔沃之路 | Quests | Easy |  | 跳舞仙人掌 (`DancingCactus`) | ToolbeltItemEquipped({'Item': 'WarpedCactiWater', 'Quantity': 1}) |
| `MelvorBase:QuestSiltedOasis` | 第二幕 - 通往梅尔沃之路 | Quests | Intermediate |  | 丝背圣甲虫 (`SilkbackScarab`), 淤泥纺丝者 (`Siltspinner`) | QuestStep:通往梅尔沃之路#0, QuestStep:通往梅尔沃之路#1, QuestStep:通往梅尔沃之路#4 |
| `MelvorBase:SiltedOasis` | 淤泥绿洲 | CombatAreas | Intermediate |  | 丝背圣甲虫 (`SilkbackScarab`), 淤泥纺丝者 (`Siltspinner`), 淤泥疾行者 (`SiltScuttler`), 淤泥蚊 (`SiltMosquito`), 淤泥聚合体 (`SiltMass`) | Quest:通往梅尔沃之路(MQ10) |
| `MelvorBase:QuestSeaCliffside` | 第二幕 - 大城市 | Quests | Intermediate |  | 海狮鹫 (`SeaGriffin`) | QuestStep:大城市#0, QuestStep:大城市#1 |
| `MelvorBase:SeaCliffside` | 海边悬崖 | CombatAreas | Intermediate |  | 海狮鹫 (`SeaGriffin`), 海鹈鹕 (`SeaPelican`), 海鸥翼兽 (`SeaGullwing`), 海天马 (`SeaPegasus`), 海龙蜥 (`SeaDrake`) | Quest:大城市(MQ11) |
| `MelvorBase:MQ13` | 第二幕 - 倒霉的占卜师 | Quests | Easy |  | 初学炼魂师 (`SoulsmithNovice`), 幼年炼魂师 (`SoulsmithWhelp`) | QuestStep:倒霉的占卜师#1 |
| `MelvorBase:MQ14` | 第二幕 - 星光满天 | Quests | Easy |  | 初学炼魂师 (`SoulsmithNovice`), 幼年炼魂师 (`SoulsmithWhelp`) | QuestStep:星光满天#1 |
| `MelvorBase:QuestColdPlunge` | 第二幕 - 寒地探秘 | Quests | Easy |  | 冰霜雪人 (`IceYeti`) | QuestStep:寒地探秘#1 |
| `MelvorBase:MQ17` | 第二幕 - 沉没之塔 | Quests | Easy |  | 近战融合体 (`MeleeAmalgamation`), 远程融合体 (`RangedAmalgamation`), 魔法融合体 (`MagicAmalgamation`), 塔尔姆 (`Talm`) | QuestStep:沉没之塔#1, QuestStep:沉没之塔#2, QuestStep:沉没之塔#3, QuestStep:沉没之塔#4 |

## 地下城（Dungeons）

| ID | 名称 | 难度 | 黑暗度 | 解锁要求 | 通关奖励 |
|---|---|---|---|---|---|
| `MelvorBase:HobgolbinCamp` | 大哥布林营地 | Easy |  | 击杀 15× 大哥布林 | 大哥布林宝箱, 0 金币 |
| `MelvorBase:HarvestFarm` | 丰收农场 | Intermediate |  | 击杀 20× 南瓜灯怪 | 丰收农场宝箱, 0 金币 |
| `MelvorBase:VenomPit` | 毒液深坑 | Advanced |  | 屠杀者大师 菲尔斯 完成任务 ≥ 5 | 毒液宝箱, 0 金币 |
| `MelvorBase:MurkwoodLair` | 黑林巢穴 | Advanced | 50 | 击杀 40× 黑林织网蛛 | 黑林宝箱, 0 金币 |
| `MelvorBase:BlackstoneGauntlet` | 黑石试炼 | Advanced |  | 击杀 60× 黑石魔像 | 黑石宝箱, 0 金币 |
| `MelvorBase:BloodSanctum` | 鲜血圣所 | Elite |  | 屠杀者大师 玛莉亚贝尔 完成任务 ≥ 10 | 鲜血圣所宝箱, 0 金币 |
| `MelvorBase:KrakensDomain` | 海怪领地 | AwHellNah |  | 击杀 200× 沉渊主脑, 钓鱼 Lv.99, 屠杀者大师 泽奥斯 完成任务 ≥ 10 | 海怪宝箱, 0 金币 |
| `MelvorBase:WurmHunt` | 地龙猎场 | Elite |  | 狩猎 Lv.92, 灵巧 Lv.92, 灵巧技巧 平衡 Lv.36, ToolbeltItemEquipped({'Item': 'WurmLure', 'Quantity': 1}) | 12-20× 沙漠地龙皮, 0 金币 |
| `MelvorBase:ShiftsandRuins` | 流沙废墟 | Elite |  | 击杀 65× 沙漠哨兵, 灵巧 Lv.82, 灵巧技巧 攀爬 Lv.30 | 0 金币 |
| `MelvorBase:GlowsquidCaverns` | 发光乌贼洞穴 | Elite |  | 击杀 80× 催眠发光乌贼, 灵巧 Lv.72, 灵巧技巧 躲避 Lv.28 | 0 金币 |
| `MelvorBase:BlackDragonsLair` | 黑龙巢穴 | Elite |  | 击杀 100× 黑龙, 灵巧 Lv.88, 灵巧技巧 绳降 Lv.35 | 黑龙宝箱, 0 金币 |
| `MelvorBase:BlightedScar` | 疫病痕地 | Elite |  | 击杀 100× 伤痕魔像, 星象学 Lv.83 | 疫病痕地宝箱, 0 金币 |
| `MelvorBase:StonehopperCave` | 石跳兽巢穴 | Easy |  | EquipmentItemEquipped({'Item': 'GasMask', 'Quantity': 1}), QuestStep:通往梅尔沃之路#4 |  |
| `MelvorBase:AbyssalVault` | 深渊宝库 | Easy |  | QuestStep:象牙藏书院#2 | 哨兵护身符 |

## 敌人与掉落表（Enemies，按 HP 等级排序）

| ID | 名称 | 元素/架势 | HP/Atk/Str/Def/Rng/Mag | 攻速(s) | 被动 | 必掉 | 概率掉落表 |
|---|---|---|---|---|---|---|---|
| `MelvorBase:ArcheryTarget` | 射箭靶 | 中立 / LongRange | 1/1/1/2/1/1 | 6.0 | RangedVulnerable |  |  |
| `MelvorBase:Golbin` | 哥布林 | 中立 / 戳刺 | 2/2/1/1/1/1 | 2.4 |  | 骨头 | 100%:[石头, 虾, 石制头盔, 石制剑] |
| `MelvorBase:GolbinScout` | 哥布林侦察员 | 中立 / 精准 | 2/1/1/2/3/1 | 2.6 |  | 骨头 | 50%:[石制箭矢, 木棒, 无头箭, 普通弓] |
| `MelvorBase:MindGolbin` | 哥布林灵术师 | 大地 / Offensive | 2/1/1/3/1/4 | 2.8 |  | 骨头 | 69%:[大气符文, 心灵符文, 无动力球体, 基础巫师帽] |
| `MelvorBase:GolbinAmbusher` | 哥布林伏击手 | 中立 / 戳刺 | 4/6/5/5/1/1 | 2.1 |  | 骨头 | 50%:[铜制匕首, 铁制匕首, 绳索, 黄宝石银戒指] |
| `MelvorBase:EvilPlant` | 邪恶植物 | 中立 / LongRange | 4/1/1/5/8/1 | 2.4 |  |  | 100%:[土豆, 土豆种子] |
| `MelvorBase:GiantChicken` | 巨型鸡 | 中立 / 打击 | 5/8/9/7/1/1 | 2.9 |  | 大型骨头 | 100%:[生鸡肉, 羽毛] |
| `MelvorBase:GreenSlime` | 绿史莱姆 | 大地 / 格挡 | 5/15/14/12/1/1 | 2.2 | Slime | 2-5× 史莱姆 | 25%:[铜制剑, 铁制剑, 铁制靴, 近战护符] |
| `MelvorBase:RedSlime` | 红史莱姆 | 火焰 / LongRange | 6/1/1/14/22/1 | 2.2 | Slime | 2-5× 史莱姆 | 25%:[铜制箭矢, 铁制箭矢, 橡木弓, 远程护符] |
| `MelvorBase:MagicCow` | 魔法奶牛 | 大气 / Defensive | 6/1/1/9/1/14 | 2.6 |  | 骨头 | 100%:[生牛肉, 牛皮, 魔法牛皮] |
| `MelvorBase:Hobgolbin` | 大哥布林 | 中立 / 打击 | 7/12/16/12/1/1 | 3.1 |  | 大型骨头 | 50%:[铜制大锤, 牛肉, 铁制大锤, 铁制靴, 潘利尔草种子] |
| `MelvorBase:BlueSlime` | 蓝史莱姆 | 水域 / Defensive | 7/1/1/16/1/25 | 2.2 | Slime | 2-5× 史莱姆 | 25%:[流水符文, 大地符文, 流水法杖, 魔法护符] |
| `MelvorBase:Scarecrow` | 稻草人 | 中立 / 劈砍 | 8/18/17/15/1/1 | 2.6 |  |  | 25%:[土豆种子, 洋葱种子, 潘利尔草种子, 酸模草种子, 农夫镰刀] |
| `MelvorBase:MangroveStrider` | 红树林水黾 | 水域 / 戳刺 | 10/33/29/26/1/1 | 2.0 |  |  | 100%:[琥珀藤叶, 刺苔叶] |
| `MelvorBase:BlackSlime` | 黑史莱姆 | 大气 / 强力 | 10/1/1/22/35/1 | 2.2 | Slime | 4-8× 史莱姆 | 20%:[黄宝石弩箭, 铁制十字弩, 钢制十字弩, 硬质皮革兜帽] |
| `MelvorBase:EnragedBoar` | 暴怒野猪 | 中立 / 戳刺 | 12/8/6/15/1/1 | 3.0 |  |  |  |
| `MelvorBase:BugSwarm` | 虫群 | 中立 / 精准 | 12/1/1/32/51/1 | 2.2 |  | 5-10× 粉尘 |  |
| `MelvorBase:JackOLantern` | 南瓜灯怪 | 火焰 / Offensive | 13/1/1/21/1/33 | 2.8 |  |  | 10%:[生菜种子, 曼塔里姆草种子, 南瓜种子, 南瓜, 南瓜头] |
| `MelvorBase:CreeperVines` | 匍匐藤蔓 | 大地 / Defensive | 14/1/1/36/1/57 | 2.6 | Ensnare |  | 65%:[大地符文, 流水符文, 大地巫师靴, 诱捕靴] |
| `MelvorBase:RainbowSlime` | 彩虹史莱姆 | 水域 / Defensive | 14/1/1/28/1/45 | 2.2 | Slime | 6-10× 史莱姆 | 25%:[大气符文, 流水符文, 大地符文, 火焰符文, 火焰巫师长袍…] |
| `MelvorBase:Bee` | 蜜蜂 | 大气 / LongRange | 14/1/1/23/36/1 | 1.4 | Stinger |  | 50%:[蜂蜜, 蛰刺者, 亚麻] |
| `MelvorBase:UndeadFarmer` | 亡灵农夫 | 中立 / 戳刺 | 15/30/30/16/1/1 | 2.6 |  |  |  |
| `MelvorBase:GhelbaktheHobChief` | 大哥布林首领格尔巴克 | 中立 / 打击 | 16/18/18/15/1/1 | 3.1 |  |  |  |
| `MelvorBase:BogBloomer` | 沼泽花妖 | 大气 / Defensive | 18/1/1/28/1/45 | 2.8 | Poisonous |  | 100%:[剧毒树茎, 精细萃取手套] |
| `MelvorBase:GiantBee` | 巨型蜜蜂 | 大气 / 精准 | 19/1/1/28/43/1 | 1.6 | Stinger |  | 40%:[蜂蜜, 向日葵种子, 蛰刺者, 养蜂人工作服] |
| `MelvorBase:GasBall` | 毒气球 | 火焰 / Offensive | 20/1/1/53/1/84 | 2.3 | Explosive |  | 100%:[精金矿石, 黑石粉末, 不息余烬手套] |
| `MelvorBase:GiantHornet` | 巨型胡蜂 | 大气 / 强力 | 23/1/1/33/51/1 | 1.7 | Stinger |  | 30%:[蛰刺者, 蓝宝石银戒指, 铆钉皮革兜帽] |
| `MelvorBase:MangroveCaterpillar` | 红树林毛毛虫 | 大气 / 格挡 | 23/49/46/40/1/1 | 2.8 |  |  | 25%:[香蕉, 苹果, 空鸟巢, 橡树种子, 柳树种子…] |
| `MelvorBase:CarrionCrow` | 食腐乌鸦 | 中立 / LongRange | 24/1/1/35/56/1 | 2.6 | Poisonous | 骨头 | 75%:[羽毛, 诺梅尔草种子, 奥克西利姆草种子] |
| `MelvorBase:Spitterfish` | 喷吐鱼 | 水域 / 精准 | 25/1/1/45/70/1 | 2.3 |  | 骨头 | 30%:[夜芦种子, 夜芦, 生鳟鱼, 红宝石弩箭] |
| `MelvorBase:AngryStonehopper` | 愤怒石跳兽 | 中立 / 打击 | 25/41/41/35/1/1 | 2.8 | Hopper |  |  |
| `MelvorBase:GrumpyGolem` | 暴躁魔像 | 中立 / 打击 | 25/26/33/25/1/1 | 3.3 |  |  |  |
| `MelvorBase:Treant` | 树人 | 大地 / 强力 | 25/1/1/36/57/1 | 3.1 | Treant | 祝福原木 | 100%:[普通原木, 木棒, 钢制头盔] |
| `MelvorBase:MurkwoodSpider` | 黑林蜘蛛 | 大气 / 戳刺 | 25/43/43/36/1/1 | 2.6 | Spider |  | 50%:[蛛丝, 精金匕首, 奥克西利姆草种子] |
| `MelvorBase:VenomousViper` | 剧毒蝰蛇 | 中立 / 精准 | 26/1/1/43/65/1 | 2.6 | Poisonous |  |  |
| `MelvorBase:ToxicSludge` | 剧毒淤泥怪 | 水域 / Defensive | 27/1/1/44/1/65 | 2.8 | Poisonous |  |  |
| `MelvorBase:AngryWasp` | 暴怒黄蜂 | 大气 / 戳刺 | 27/44/44/38/1/1 | 1.8 | Stinger |  | 75%:[蛰刺者, 螫针箭矢, 钢制匕首] |
| `MelvorBase:Sailfish` | 旗鱼 | 水域 / 劈砍 | 28/57/56/48/1/1 | 2.3 |  | 骨头 | 30%:[夜芦种子, 夜芦, 羽毛, 秘银弯刀, 生鲑鱼] |
| `MelvorBase:SiltMosquito` | 淤泥蚊 | 中立 / 精准 | 28/1/1/52/80/1 | 2.2 | SiltBurns |  | 100%:[粉尘, 淤泥堆, 韧性药水P2-A, 精金标枪, 淤泥标枪] |
| `MelvorBase:MangroveMantis` | 红树林螳螂 | 大地 / 劈砍 | 28/55/51/44/1/1 | 2.6 | Sharp |  | 20%:[秘银弯刀, 精金弯刀, 秘银护身匕首, 精金护身匕首, 螳螂护身匕首] |
| `MelvorBase:SilkbackScarab` | 丝背圣甲虫 | 中立 / 格挡 | 30/47/47/40/1/1 | 3.1 | SiltBurns |  | 100%:[红宝石银戒指, 红宝石银护符, 未加工的红宝石, 淤泥堆, 圣甲虫护身符…] |
| `MelvorBase:ToxicRazorfish` | 剧毒刃鱼 | 水域 / 劈砍 | 30/50/48/41/1/1 | 2.4 | Poisonous | 骨头 | 55%:[生鲑鱼, 生鳟鱼, 剧毒树脂, 毒刃弯刀] |
| `MelvorBase:MorgistheGraveCorruptor` | 墓地腐化者莫吉斯 | 火焰 / Offensive | 30/1/1/26/1/40 | 2.8 |  |  |  |
| `MelvorBase:PoisonousSerpent` | 毒蛇 | 中立 / 精准 | 30/1/1/45/67/1 | 2.6 | Poisonous |  |  |
| `MelvorBase:WillOWisp` | 鬼火 | 火焰 / Defensive | 30/1/1/41/1/65 | 2.6 | BurningBody | 魔法尘 | 50%:[灰烬, 鬼火提灯] |
| `MelvorBase:Siltspinner` | 淤泥纺丝者 | 中立 / 精准 | 32/1/1/42/66/1 | 2.8 | SiltBurns |  | 100%:[钢制箭矢, 秘银箭矢, 精金箭矢, 蛛丝, 淤泥堆…] |
| `MelvorBase:MurkwoodTrapper` | 黑林陷阱蛛 | 大气 / 戳刺 | 32/50/50/42/1/1 | 2.6 | Spider |  | 65%:[蛛丝, 钢制靴, 秘银靴, 蛛丝靴] |
| `MelvorBase:NightfangFish` | 暗夜獠牙鱼 | 水域 / 戳刺 | 33/61/59/51/1/1 | 2.4 |  | 骨头 | 30%:[夜芦种子, 夜芦, 钢制匕首, 秘银匕首, 暗夜獠牙匕首] |
| `MelvorBase:RoyalBee` | 皇族蜜蜂 | 大气 / Offensive | 33/1/1/43/1/68 | 1.9 | Stinger |  | 100%:[蜂蜜, 万寿菊种子, 蛰刺者, 皇族蜂蜜, 大蜂巢] |
| `MelvorBase:Culfish` | 库尔鱼 | 水域 / Defensive | 35/1/1/54/1/84 | 2.5 |  |  | 30%:[夜芦种子, 夜芦, 躯体符文, 库尔鱼盾牌] |
| `MelvorBase:ToxicMoth` | 毒蛾 | 大气 / Defensive | 35/1/1/44/1/70 | 2.8 | Poisonous |  | 55%:[混沌符文, 死亡符文, 毒粉魔杖] |
| `MelvorBase:OakTreant` | 橡树人 | 大地 / 格挡 | 36/54/55/45/1/1 | 3.1 | Treant | 祝福橡木 | 60%:[橡木, 琥珀藤叶, 木棒, 萌芽之靴, 橡树种子] |
| `MelvorBase:SeaGriffin` | 海狮鹫 | 大气 / 强力 | 36/1/1/45/70/1 | 2.7 | WindRider | 大型骨头 | 100%:[生鲭鱼, 红宝石弩箭, 远程药水P2-A, 精金双手十字弩, 锁子甲背心…] |
| `MelvorBase:Wolf` | 狼 | 中立 / 劈砍 | 36/59/58/49/1/1 | 2.4 | Bleed25 | 骨头 | 100%:[狼毛, 狼牙, 生牛肉, 精金弯刀, 流血免疫戒指] |
| `MelvorBase:SpiritStag` | 灵鹿 | 中立 / 戳刺 | 37/59/58/49/1/1 | 2.7 | Spirit | 魔法尘 | 40%:[皮革, 精金护身匕首, 诺梅尔草种子, 蓝宝石, 灵鹿头盔] |
| `MelvorBase:SiltScuttler` | 淤泥疾行者 | 中立 / 格挡 | 38/55/55/47/1/1 | 3.2 | SiltBurns |  | 100%:[钢制盾牌, 秘银盾牌, 精金盾牌, 淤泥堆, 淤泥贝壳盾牌] |
| `MelvorBase:MurkwoodSpinner` | 黑林纺丝蛛 | 大气 / LongRange | 38/1/1/47/74/1 | 2.6 | Spider |  | 65%:[蛛丝, 铆钉皮革护腕, 蛛丝护腕] |
| `MelvorBase:BlightedTorfish` | 疫病托尔鱼 | 水域 / 格挡 | 39/67/67/56/1/1 | 2.8 | Starblighted | 大型骨头 | 30%:[夜芦种子, 夜芦, 红宝石银护符, 绿宝石银戒指, 托尔鱼胸甲] |
| `MelvorBase:SeaPelican` | 海鹈鹕 | 中立 / 格挡 | 40/62/62/53/1/1 | 2.9 | WindRider | 大型骨头 | 100%:[羽毛, 生鲭鱼, 生鳕鱼, 钓鱼药水P2-A, 精金剑…] |
| `MelvorBase:Plaguewing` | 瘟疫之翼 | 中立 / 精准 | 42/1/1/49/78/1 | 2.4 | Poisonous | 骨头 | 35%:[蓝宝石弩箭, 远程护符, 感染双手十字弩, 瘟翼之心, 毒荚] |
| `MelvorBase:Harpy` | 鹰身女妖 | 中立 / LongRange | 45/1/1/51/81/1 | 2.2 |  | 大型骨头 | 50%:[鹰身女妖的羽毛, 鹰身女妖靴, 精金箭矢, 锁子甲靴, 马鹿皮革长裤…] |
| `MelvorBase:MurkwoodBroodlings` | 黑林幼蛛 | 大气 / 戳刺 | 46/65/59/52/1/1 | 2.4 | Spider |  | 100%:[巢虫卵] |
| `MelvorBase:DireWolf` | 恐狼 | 中立 / 劈砍 | 47/65/64/54/1/1 | 2.4 | Bleed25 | 大型骨头 | 100%:[狼毛, 狼牙, 生牛肉, 精金双手剑, 恐狼斗篷] |
| `MelvorBase:WillowTreant` | 柳树人 | 大地 / Defensive | 48/1/1/53/1/84 | 3.1 | Treant | 祝福柳木 | 50%:[柳木, 刺苔叶, 木棒, 树人项链, 灰烬之地地图…] |
| `MelvorBase:SeaGullwing` | 海鸥翼兽 | 中立 / LongRange | 48/1/1/56/87/1 | 2.5 | WindRider | 大型骨头 | 100%:[羽毛, 枫木弓, 精金箭矢, 符文箭矢, 生鳕鱼…] |
| `MelvorBase:MeleeSentinelMinion` | 哨兵仆从 | 中立 / 格挡 | 50/52/52/45/1/1 | 3.0 | Unwavering |  |  |
| `MelvorBase:RangedSentinelMinion` | 哨兵仆从 | 中立 / LongRange | 50/1/1/45/70/1 | 3.0 | Unwavering |  |  |
| `MelvorBase:MagicSentinelMinion` | 哨兵仆从 | 大气 / Defensive | 50/1/1/45/1/70 | 3.0 | Unwavering |  |  |
| `MelvorBase:StoneGargoyle` | 岩石石像鬼 | 大地 / 劈砍 | 50/72/68/60/1/1 | 2.6 | Petrify | 祝福核心 | 100%:[石头, 符文矿石, 银锭, 金锭, 石化护符…] |
| `MelvorBase:MurkwoodWeaver` | 黑林织网蛛 | 大气 / Offensive | 51/1/1/55/1/88 | 2.8 | Spider |  | 40%:[死亡符文, 蛛丝, 魔法护符, 剧毒织网蛛帽, 织工手套] |
| `MelvorBase:BlackstoneRoller` | 黑石碾压兽 | 中立 / 格挡 | 52/68/68/57/1/1 | 2.5 | BurningBody | 祝福核心 | 100%:[符文矿石, 符文靴, 未加工的红宝石, 黑石粉末, 黑石] |
| `MelvorBase:Drake` | 龙蜥 | 火焰 / 强力 | 53/1/1/45/70/1 | 2.5 |  | 小型龙骨 | 20%:[黄宝石弩箭, 蓝宝石弩箭, 钢制箭矢, 秘银箭矢, 精金箭矢] |
| `MelvorBase:StoneElemental` | 岩石元素 | 大地 / 强力 | 55/1/1/59/94/1 | 2.8 |  | 祝福核心 | 75%:[石头, 精金标枪, 精金双手投掷锤, 符文标枪, 符文双手投掷锤…] |
| `MelvorBase:BabyBlackDragon` | 黑龙幼崽 | 火焰 / 强力 | 57/1/1/60/90/1 | 2.8 | BlackDragon |  |  |
| `MelvorBase:SavageDireWolf` | 凶暴恐狼 | 中立 / 劈砍 | 60/75/75/63/1/1 | 2.4 | Bleed25 | 大型骨头 | 100%:[狼毛, 狼牙, 生牛肉, 符文弯刀, 撕裂爪击钩爪] |
| `MelvorBase:SeaPegasus` | 海天马 | 大气 / Offensive | 60/1/1/62/1/97 | 3.0 | WindRider | 魔法尘 | 100%:[大气符文, 衰败符文, 大气狂怒法杖, 烟霭巫师长袍, 魔法护符…] |
| `MelvorBase:PhantasmOrb` | 幻影法球 | 水域 / Offensive | 61/1/1/61/1/96 | 2.7 | Spirit | 魔法尘 | 100%:[死亡符文, 协调精华, 蓝宝石金戒指, 蓝宝石金护符, 火焰奥秘魔杖…] |
| `MelvorBase:PhantasmWraith` | 幻影灵射手 | 水域 / 精准 | 61/1/1/61/96/1 | 3.1 | Spirit | 魔法尘 | 100%:[符文箭矢, 绿宝石弩箭, 协调精华, 绿宝石金戒指, 绿宝石金护符…] |
| `MelvorBase:PhantasmKnight` | 幻影骑士 | 水域 / 格挡 | 61/76/68/61/1/1 | 2.7 | Spirit | 魔法尘 | 60%:[符文剑, 符文护身匕首, 协调精华, 红宝石金戒指, 红宝石金护符…] |
| `MelvorBase:SandScorpion` | 沙漠蝎 | 大地 / 打击 | 61/70/70/59/1/1 | 2.9 | SandCovered |  | 50%:[精金大锤, 符文大锤, 黎明钢大锤, 蝎尾, 剧毒腺体] |
| `MelvorBase:SpikySlug` | 尖刺蛞蝓 | 火焰 / Defensive | 63/1/1/60/1/96 | 2.7 | BurningBody |  | 100%:[焦炭, 灰烬, 燃烧免疫戒指, 黑石粉末, 黑石] |
| `MelvorBase:PhantasmGuardian` | 幻影守卫 | 水域 / Defensive | 64/1/1/63/1/100 | 2.7 | Spirit | 魔法尘 | 100%:[符文靴, 符文头盔, 协调精华, 钻石金戒指, 钻石金护符…] |
| `MelvorBase:Wyvern` | 亚龙 | 中立 / 打击 | 65/60/57/52/1/1 | 2.6 | Wyvern | 小型龙骨 | 100%:[精金双手剑, 精金胫甲, 精金头盔, 震慑猛击大剑, 近战护符…] |
| `MelvorBase:SandNomad` | 沙漠游牧者 | 大气 / 戳刺 | 68/77/71/62/1/1 | 2.4 | SandCovered | 骨头 | 25%:[精金匕首, 符文匕首, 黎明钢匕首, 沙漠游牧者斗篷, 游牧者烹饪锅] |
| `MelvorBase:BlackstoneShooter` | 黑石射手 | 火焰 / 强力 | 69/1/1/65/103/1 | 2.6 | BurningBody | 祝福核心 | 100%:[红宝石弩箭, 黑石弩箭, 蒸汽喷射十字弩, 黑石粉末, 黑石] |
| `MelvorBase:SandSpitter` | 喷沙怪 | 大地 / 精准 | 70/1/1/65/100/1 | 2.6 |  | 骨头 | 50%:[砂石, 一桶沙, 符文箭头, 扬沙手套] |
| `MelvorBase:YoungBlackDragon` | 幼年黑龙 | 火焰 / 强力 | 73/1/1/69/100/1 | 2.8 | BlackDragon |  |  |
| `MelvorBase:SandNomadTrapper` | 沙漠游牧者捕猎者 | 大地 / 精准 | 74/1/1/65/103/1 | 2.6 | SandCovered | 骨头 | 20%:[精金十字弩, 符文十字弩, 黎明钢十字弩, 绿宝石弩箭, 流沙陷阱网] |
| `MelvorBase:GreenDragon` | 绿龙 | 火焰 / 强力 | 74/1/1/55/85/1 | 2.6 | Dragonscales | 小型龙骨 | 100%:[绿龙皮, 小型绿龙鳞, 龙牙缝合套组] |
| `MelvorBase:SoulsmithWhelp` | 幼年炼魂师 | 中立 / 劈砍 | 75/65/64/55/1/1 | 2.4 | Bleed25 |  |  |
| `MelvorBase:BlackstoneGolem` | 黑石魔像 | 火焰 / 打击 | 78/83/84/70/1/1 | 3.1 | BurningBody | 祝福铁核心 | 100%:[符文矿石, 龙岩矿石, 黑石粉末, 黑石, 黑石魔像核心…] |
| `MelvorBase:SandMummy` | 沙漠木乃伊 | 中立 / 劈砍 | 79/79/78/69/1/1 | 3.0 |  | 骨头 | 10%:[红宝石银护符, 绿宝石银护符, 钻石银护符, 红宝石银戒指, 绿宝石银戒指…] |
| `MelvorBase:GlowingJellyfish` | 发光水母 | 水域 / Defensive | 80/1/1/70/1/108 | 3.0 | Stinger |  | 100%:[生发光水母, 生荧光鳍鱼] |
| `MelvorBase:SiltMass` | 淤泥聚合体 | 水域 / Defensive | 80/1/1/58/1/90 | 3.0 | SiltBurns |  | 100%:[流水符文, 大地符文, 死亡符文, 泥土巫师帽, 泥土巫师下装…] |
| `MelvorBase:WindDrifter` | 风之游魂 | 大气 / LongRange | 80/1/1/75/119/1 | 2.3 | RangedVulnerable | 大型骨头 | 100%:[拉克斯草种子, 风之游魂护符, 闪光粉尘, 远程药水P2-A] |
| `MelvorBase:KythisstheVenomQueen` | 毒液女王凯西斯 | 中立 / 精准 | 82/1/1/45/69/1 | 2.8 | Poisonous |  |  |
| `MelvorBase:TaintedTreant` | 腐化树人 | 大气 / Defensive | 82/1/1/35/1/55 | 3.3 | Treant | 腐化树人插枝 |  |
| `MelvorBase:GlowingLurker` | 微光潜伏者 | 中立 / 格挡 | 83/82/82/71/1/1 | 2.7 |  | 大型骨头 | 75%:[生海鲈鱼, 生狮子鱼, 巨型鱼饵, 微光潜伏者斗篷] |
| `MelvorBase:BlueDragon` | 蓝龙 | 火焰 / 强力 | 85/1/1/65/100/1 | 2.6 | Dragonscales | 小型龙骨 | 100%:[蓝龙皮, 小型蓝龙鳞] |
| `MelvorBase:SandNomadWarrior` | 沙漠游牧者战士 | 大气 / 劈砍 | 86/82/82/69/1/1 | 2.4 | SandCovered | 骨头 | 20%:[精金盾牌, 符文盾牌, 黎明钢盾牌, 龙岩盾牌, 覆沙腰带] |
| `MelvorBase:Glowsquid` | 发光乌贼 | 水域 / Defensive | 88/1/1/72/1/111 | 2.8 | Hypnotic |  | 50%:[催眠石, 生发光乌贼, 钻石银护符, 迷魂魔杖] |
| `MelvorBase:Vampire` | 吸血鬼 | 中立 / 戳刺 | 88/93/93/78/1/1 | 2.8 |  | 血灰烬 | 30%:[近战护符, 红宝石金戒指, 吸血鬼斗篷, 吸血鬼獠牙, 巴伦托尔草种子] |
| `MelvorBase:Nightwing` | 夜翼兽 | 中立 / 精准 | 89/1/1/78/124/1 | 2.8 |  | 大型骨头 | 40%:[绿宝石弩箭, 钻石弩箭, 远程护符, 马鹿皮, 驯鹿皮…] |
| `MelvorBase:MatureStonehopper` | 成年石跳兽 | 中立 / 打击 | 90/49/50/42/1/1 | 2.8 | Hopper |  |  |
| `MelvorBase:DarkWizard` | 黑暗巫师 | 火焰 / Offensive | 90/1/1/78/1/124 | 2.8 |  | 骨头 | 40%:[鲜血符文, 衰败符文, 魔法护符, 黑暗巫师斗篷, 巴伦托尔草种子…] |
| `MelvorBase:SandDrake` | 沙漠龙蜥 | 大地 / 格挡 | 91/85/84/73/1/1 | 2.4 |  | 小型龙骨 | 65%:[符文靴, 硬质马鹿皮革靴, 泥土巫师靴, 沙地行走靴, 沙龙蜥鳞片] |
| `MelvorBase:Dreadspine` | 恐棘远射手 | 中立 / LongRange | 92/1/1/79/126/1 | 2.3 | Poisonous | 骨头 | 40%:[龙骨箭矢, 龙骨弩箭, 红杉木弓, 毒药袋, 巴伦托尔草种子] |
| `MelvorBase:GlowingEel` | 发光鳗鱼 | 中立 / 打击 | 93/85/84/73/1/1 | 2.6 |  |  | 50%:[黎明钢护身匕首, 龙岩护身匕首, 生金枪鱼, 雷霆新星护身匕首] |
| `MelvorBase:SandSentinel` | 沙漠哨兵 | 大地 / Offensive | 93/1/1/77/1/119 | 2.8 |  | 祝福铁核心 | 50%:[砂石, 陶土, 银锭, 沙浪魔杖] |
| `MelvorBase:ShiftsandGuardianSentinel` | 流沙守护哨兵 | 大地 / Defensive | 96/1/1/82/1/130 | 2.8 |  |  |  |
| `MelvorBase:HypnoticGlowsquid` | 催眠发光乌贼 | 水域 / Defensive | 98/1/1/73/1/113 | 2.8 | Hypnotic |  | 50%:[流水符文, 流水狂怒魔杖, 流水狂怒法杖, 生发光乌贼, 催眠石…] |
| `MelvorBase:SandNomadMage` | 沙漠游牧者法师 | 大地 / Offensive | 99/1/1/73/1/116 | 2.8 | SandCovered | 骨头 | 25%:[死亡符文, 大气符文, 大地符文, 衰败符文, 附魔沙球…] |
| `MelvorBase:RangedAmalgamation` | 远程融合体 | 中立 / 强力 | 105/1/1/67/105/1 | 3.0 | RangedVulnerable | 融合怪灰烬 |  |
| `MelvorBase:ArcaneSentinel` | 奥术哨兵 | 大气 / Defensive | 110/1/1/50/1/78 | 3.0 | ShockTrap |  |  |
| `MelvorBase:ZuraxatheBroodMother` | 育母祖拉克萨 | 大气 / 戳刺 | 110/78/70/57/1/1 | 2.7 | Spider |  |  |
| `MelvorBase:MagicAmalgamation` | 魔法融合体 | 大地 / Offensive | 110/1/1/67/1/105 | 3.0 | MagicVulnerable | 融合怪灰烬 |  |
| `MelvorBase:MeleeAmalgamation` | 近战融合体 | 中立 / 劈砍 | 115/78/78/67/1/1 | 3.2 | MeleeVulnerable | 融合怪灰烬 |  |
| `MelvorBase:WindElemental` | 风元素 | 大气 / Defensive | 115/1/1/78/1/120 | 2.4 | Windmaker | 魔法尘 | 100%:[大气符文, 衰败符文, 元素巫师靴, 闪光粉尘, 风障戒指] |
| `MelvorBase:ElderVampire` | 上古吸血鬼 | 中立 / 戳刺 | 120/97/94/80/1/1 | 2.4 |  | 血灰烬 | 30%:[吸血鬼獠牙, 上古吸血鬼戒指, 金锭, 钻石, 巴伦托尔草种子] |
| `MelvorBase:SeaDrake` | 海龙蜥 | 水域 / 劈砍 | 122/82/82/70/1/1 | 2.6 | WindRider | 龙骨 | 100%:[符文手套, 符文靴, 黎明钢胸甲, 黎明钢弯刀, 近战护符…] |
| `MelvorBase:ScarGolem` | 伤痕魔像 | 大地 / 打击 | 125/95/97/82/1/1 | 3.2 |  | 祝福铁核心 | 30%:[熔融玻璃, 陨石矿石, 未加工的钻石, 金色星尘, 共鸣创痕石] |
| `MelvorBase:Zephyr` | 和风之灵 | 大气 / 强力 | 125/1/1/81/125/1 | 2.3 | Windmaker | 大型骨头 | 100%:[羽毛, 绿宝石弩箭, 钻石弩箭, 闪光粉尘, 风舞护身符] |
| `MelvorBase:DisorientatingGlowsquid` | 致幻发光乌贼 | 水域 / Defensive | 125/1/1/74/1/115 | 2.8 |  |  |  |
| `MelvorBase:Dracolith` | 龙纹岩 | 火焰 / 强力 | 125/1/1/94/145/1 | 3.2 | Dracolith | 大型龙骨 | 60%:[煤炭, 石头, 符文矿石, 龙岩矿石, 熔融玻璃…] |
| `MelvorBase:DracolithWyrm` | 龙纹岩地龙 | 火焰 / Offensive | 128/1/1/94/1/145 | 3.2 | Dracolith | 大型龙骨 | 60%:[煤炭, 金锭, 火焰符文, 龙岩矿石, 熔融玻璃…] |
| `MelvorBase:RedDragon` | 红龙 | 火焰 / 强力 | 130/1/1/75/116/1 | 2.6 | Dragonscales | 龙骨 | 100%:[红龙皮, 小型红龙鳞, 龙骨外壳] |
| `MelvorBase:DracolithRavager` | 龙纹岩掠夺者 | 火焰 / 打击 | 133/110/110/95/1/1 | 3.2 | Dracolith | 大型龙骨 | 50%:[煤炭, 金锭, 未加工的钻石, 龙岩矿石, 熔融玻璃…] |
| `MelvorBase:SoulsmithNovice` | 初学炼魂师 | 水域 / Defensive | 135/1/1/55/1/85 | 2.8 | CorruptingTouch |  |  |
| `MelvorBase:DracolithSpitfire` | 龙纹岩喷火 | 火焰 / 精准 | 136/1/1/95/147/1 | 3.2 | Dracolith | 大型龙骨 | 65%:[煤炭, 金锭, 钻石弩箭, 龙岩矿石, 熔融玻璃…] |
| `MelvorBase:ElderWyvern` | 上古亚龙 | 中立 / 打击 | 140/96/96/83/1/1 | 2.9 | Wyvern | 龙骨 | 20%:[龙岩锭, 亚龙角, 灼烧粉末, 龙岩大锤, 红宝石金护符] |
| `MelvorBase:StormLynx` | 风暴猞猁 | 大气 / 强力 | 140/1/1/92/142/1 | 2.6 | StormWrapped | 大型骨头 | 25%:[风暴猞猁皮, 绿宝石弩箭, 钻石弩箭, 绿宝石金护符, 驯鹿皮革背心…] |
| `MelvorBase:TornadicElemental` | 龙卷风元素 | 大气 / Offensive | 140/1/1/83/1/129 | 2.4 | Windmaker | 魔法尘 | 100%:[大气符文, 衰败符文, 元素巫师帽, 闪光粉尘, 龙卷风法杖] |
| `MelvorBase:KelsarinWastelander` | 凯尔萨林荒原居民 | 中立 / 劈砍 | 145/108/107/93/1/1 | 2.6 | Rage | 骨头 | 50%:[钢锭, 符文锭, 龙岩弯刀, 疤颚兽护符, 骨制外壳…] |
| `MelvorBase:KelsarinSkirmisher` | 凯尔萨林游击兵 | 大地 / 精准 | 148/1/1/93/143/1 | 2.4 | Rage | 骨头 | 50%:[龙岩标枪, 凯尔萨林标枪, 血鹰护符, 凯尔萨林手套] |
| `MelvorBase:BloodImp` | 血妖精 | 大气 / 戳刺 | 148/100/98/87/1/1 | 2.4 | BloodCirculation |  | 60%:[符文匕首, 龙岩匕首, 鲜血切割匕首, 鲜血催化剂] |
| `MelvorBase:StormFang` | 风暴獠牙 | 大气 / 戳刺 | 148/107/106/92/1/1 | 2.4 | StormWrapped | 大型骨头 | 25%:[风暴獠牙, 符文匕首, 黎明钢匕首, 龙岩匕首, 龙岩胸甲…] |
| `MelvorBase:BlackDragon` | 黑龙 | 火焰 / 强力 | 148/1/1/85/131/1 | 2.9 | BlackDragon | 龙骨 | 100%:[黑龙皮, 龙岩锭, 焦炭, 灼烧粉末, 小型黑龙鳞] |
| `MelvorBase:DracolithTyrant` | 龙纹岩暴君 | 火焰 / Offensive | 148/1/1/96/1/147 | 3.2 | Dracolith | 大型龙骨 | 75%:[煤炭, 金锭, 大地符文, 火焰符文, 龙岩矿石…] |
| `MelvorBase:StarblightedWarrior` | 星蚀战士 | 大地 / 格挡 | 150/93/93/80/1/1 | 2.5 | Starblighted | 骨头 | 30%:[龙岩剑, 鲻鱼, 星蚀粉尘袋, 超级近战药水P1-A, 龙岩头盔…] |
| `MelvorBase:StarblightedMage` | 星蚀法师 | 水域 / Offensive | 150/1/1/80/1/124 | 2.7 | Starblighted | 骨头 | 30%:[星象符文, 衰败符文, 星蚀粉尘袋, 超级魔法药水P1-A, 元素巫师帽…] |
| `MelvorBase:StarblightMarksman` | 星蚀神射手 | 火焰 / 精准 | 150/1/1/80/124/1 | 2.9 | Starblighted | 骨头 | 30%:[绿宝石弩箭, 钻石弩箭, 星蚀粉尘袋, 超级远程药水P1-A, 驯鹿皮革兜帽…] |
| `MelvorBase:Moongazer` | 望月者 | 大地 / Offensive | 150/1/1/81/1/126 | 2.8 | Starblighted | 魔法尘 | 30%:[星象符文, 星尘, 陨石矿石, 纯净精华, 望月者眼镜] |
| `MelvorBase:KelsarinMauler` | 凯尔萨林猛击者 | 大地 / 打击 | 152/109/108/93/1/1 | 3.3 | Rage | 骨头 | 50%:[猎兽者下装IV, 红宝石金护符, 龙岩大锤, 龙岩手套, 凯尔萨林大槌] |
| `MelvorBase:WindRipperDrake` | 裂风龙蜥 | 大气 / 精准 | 153/1/1/85/131/1 | 2.3 | Windmaker | 龙骨 | 100%:[龙骨箭矢, 龙岩箭矢, 幽灵箭矢, 闪光粉尘, 裂风者鳞片] |
| `MelvorBase:SapphireDragon` | 蓝宝石龙 | 火焰 / Defensive | 155/1/1/86/1/133 | 2.9 | Gemscales | 大型龙骨 | 25%:[未加工的蓝宝石, 灼烧粉末, 龙岩锭, 元素巫师下装, 蓝宝石碎片] |
| `MelvorBase:DancingCactus` | 跳舞仙人掌 | 中立 / 精准 | 155/1/1/40/63/1 | 1.7 | ThornBody | 荆棘带扣 |  |
| `MelvorBase:KelsarinArcher` | 凯尔萨林弓箭手 | 大地 / LongRange | 156/1/1/93/144/1 | 2.7 | Rage | 骨头 | 50%:[驯鹿皮革长裤, 龙岩箭矢, 龙骨箭矢, 幽灵箭矢, 凯尔萨林弓] |
| `MelvorBase:StormElemental` | 风暴元素 | 大气 / Offensive | 156/1/1/92/1/142 | 2.8 | StormWrapped | 魔法尘 | 25%:[风暴元素核心, 大气符文, 流水符文, 大气奥秘魔杖, 元素巫师长袍…] |
| `MelvorBase:DrownedCrewman` | 沉渊船员 | 水域 / 劈砍 | 157/103/102/91/1/1 | 2.6 | Hivemind | 骨头 | 20%:[蓝宝石金戒指, 钻石银戒指, 钻石金戒指, 母巢帽] |
| `MelvorBase:KelsarinWarmage` | 凯尔萨林战斗法师 | 大地 / Offensive | 159/1/1/94/1/145 | 2.7 | Rage | 骨头 | 50%:[大地符文, 大气符文, 灵魂符文, 元素巫师下装, 大地狂怒法杖…] |
| `MelvorBase:DrownedRifleman` | 沉渊步枪手 | 水域 / LongRange | 162/1/1/92/138/1 | 2.9 | Hivemind | 骨头 | 20%:[硬质马鹿皮革护腕, 铆钉马鹿皮革护腕, 龙岩双手十字弩, 钻石弩箭, 沉渊护腕] |
| `MelvorBase:RubyDragon` | 红宝石龙 | 火焰 / 打击 | 165/101/100/87/1/1 | 2.9 | Gemscales | 大型龙骨 | 25%:[未加工的红宝石, 灼烧粉末, 龙岩锭, 龙岩胫甲, 红宝石碎片] |
| `MelvorBase:StormBeast` | 风暴兽 | 中立 / 打击 | 165/107/107/92/1/1 | 2.8 | StormWrapped | 巨型骨头 | 50%:[符文盾牌, 黎明钢盾牌, 龙岩盾牌, 风暴精华, 瓶中风暴] |
| `MelvorBase:DrownedQuartermaster` | 沉渊军需官 | 水域 / 劈砍 | 168/105/105/93/1/1 | 2.6 | Hivemind | 骨头 | 20%:[龙岩靴, 元素巫师靴, 驯鹿皮革靴, 沉渊靴] |
| `MelvorBase:DrownedPossessor` | 沉渊附身者 | 水域 / Offensive | 168/1/1/93/1/140 | 2.8 | Hivemind | 骨头 | 20%:[流水巫师长袍, 泥土巫师长袍, 元素巫师长袍, 心灵汲取饰章] |
| `MelvorBase:BloodHound` | 血猎犬 | 中立 / 劈砍 | 170/102/102/88/1/1 | 2.6 | BloodCirculation |  | 60%:[符文靴, 龙岩靴, 血之气息戒指, 鲜血催化剂, 鲜血靴] |
| `MelvorBase:DrownedPirateCaptain` | 沉渊海盗船长 | 水域 / 格挡 | 175/106/106/93/1/1 | 2.6 | Hivemind | 骨头 | 20%:[驯鹿皮革兜帽, 龙岩头盔, 元素巫师帽, 沉渊护身匕首] |
| `MelvorBase:EmeraldDragon` | 绿宝石龙 | 火焰 / 强力 | 175/1/1/88/136/1 | 2.9 | Gemscales | 大型龙骨 | 25%:[未加工的绿宝石, 灼烧粉末, 龙岩锭, 驯鹿皮革长裤, 绿宝石碎片] |
| `MelvorBase:BloodFiend` | 血魔 | 中立 / 精准 | 195/1/1/89/139/1 | 2.7 | BloodCirculation |  | 50%:[红杉木弓, 符文箭矢, 龙岩箭矢, 血弹散射弓, 鲜血催化剂] |
| `MelvorBase:BloodSummoner` | 鲜血召唤师 | 水域 / Defensive | 195/1/1/89/1/139 | 2.7 | BloodCirculation |  | 50%:[流水狂怒法杖, 鲜血符文, 衰败符文, 鲜血尖刺法杖, 鲜血催化剂] |
| `MelvorBase:BloodReaper` | 鲜血收割者 | 水域 / 劈砍 | 195/104/104/89/1/1 | 2.7 | BloodCirculation |  | 50%:[符文双手剑, 龙岩双手剑, 龙岩锭, 鲜血收割镰刀, 鲜血催化剂] |
| `MelvorBase:MagmortheMoltenBehemoth` | 熔岩巨兽玛格摩尔 | 火焰 / 打击 | 200/87/86/72/1/1 | 3.6 | BurningBody |  |  |
| `MelvorBase:DrownedOne` | 沉渊者 | 水域 / Defensive | 210/1/1/94/1/147 | 2.6 | Hivemind | 骨头 | 20%:[流水符文, 衰败符文, 灵魂符文, 流水狂怒魔杖, 生发光乌贼…] |
| `MelvorBase:DrownedVessel` | 沉渊之躯 | 水域 / LongRange | 215/1/1/94/147/1 | 2.6 | Hivemind | 骨头 | 20%:[红宝石弩箭, 绿宝石弩箭, 钻石弩箭, 龙岩十字弩, 金锭…] |
| `MelvorBase:BabyWurm` | 地龙幼崽 | 大地 / 打击 | 220/92/92/80/1/1 | 3.0 | Sandstorm | 巨型骨头 | 100%:[砂石, 黎明钢矛, 龙岩矛, 沙暴戒指, 地龙诱饵] |
| `MelvorBase:Ringleader` | 幕后头目 | 中立 / 打击 | 236/46/46/39/1/1 | 3.1 | OverwhelmingStrength | 斗士腰带 |  |
| `MelvorBase:DrownedFlayer` | 沉渊剥皮怪 | 水域 / 劈砍 | 247/110/110/94/1/1 | 2.6 | Hivemind | 骨头 | 20%:[精金弯刀, 符文弯刀, 龙岩弯刀, 钻石金戒指, 剥皮之握鞭子…] |
| `MelvorBase:Krakeling` | 小克拉肯 | 水域 / 打击 | 255/105/114/94/1/1 | 3.0 | Hivemind | 巨型骨头 | 20%:[精金盾牌, 符文盾牌, 龙岩盾牌, 钻石金护符, 小克拉肯盾牌…] |
| `MelvorBase:DrownedOvermind` | 沉渊主脑 | 水域 / Defensive | 260/1/1/94/1/149 | 3.0 | Hivemind | 骨头 | 20%:[流水符文, 鲜血符文, 灵魂符文, 火焰狂怒魔杖, 翡翠…] |
| `MelvorBase:QazaraktheShiftsandGuardian` | 流沙守护者卡扎拉克 | 大地 / Offensive | 275/1/1/82/1/130 | 2.8 |  |  |  |
| `MelvorBase:EraxitheBlightedScar` | 疫病之痕埃拉克西 | 大地 / 劈砍 | 360/97/97/83/1/1 | 2.7 | Starblighted |  |  |
| `MelvorBase:SanguistheCrimsonArcanist` | 绯红秘术师桑吉斯 | 水域 / Defensive | 370/1/1/90/1/141 | 2.8 | BloodCirculation |  |  |
| `MelvorBase:MesmeristheSlumberingPrincess` | 沉睡公主梅斯梅里斯 | 水域 / Defensive | 375/1/1/75/1/117 | 2.8 | Hypnotic |  |  |
| `MelvorBase:IceYeti` | 冰霜雪人 | 中立 / 强力 | 420/1/1/60/94/1 | 2.8 | OverwhelmingStrength | 寒冰绞线 |  |
| `MelvorBase:StormDragon` | 风暴龙 | 大气 / 强力 | 420/1/1/93/143/1 | 3.0 | StormWrapped | 大型龙骨 | 100%:[风暴龙皮, 龙骨弩箭, 风暴精华, 风暴龙皮护腕] |
| `MelvorBase:Talm` | 塔尔姆 | 中立 / 劈砍 | 650/83/78/69/1/1 | 2.8 | FleshMending | 愈合血肉 |  |
| `MelvorBase:KingBlackDragon` | 黑龙王 | 火焰 / 强力 | 660/1/1/88/140/1 | 3.0 | BlackDragon |  |  |
| `MelvorBase:KingOyadazminis` | 奥亚达兹米尼斯国王 | 中立 / 劈砍 | 1000/81/83/70/1/1 | 3.0 | DwarvenPride |  |  |
| `MelvorBase:SoulsmithLieutenant` | 炼魂师副官 | 大气 / Offensive | 1100/1/1/80/1/125 | 2.1 | SmokeBody |  |  |
| `MelvorBase:SandWurm` | 沙漠地龙 | 大地 / 打击 | 1200/107/106/92/1/1 | 3.4 | Sandstorm |  |  |
| `MelvorBase:FlamberianDefector` | 弗拉姆贝里叛逃者 | 火焰 / 精准 | 1300/1/1/85/132/1 | 2.8 | InnerFlame |  |  |
| `MelvorBase:ShamblingBeastPhase1` | 跛行兽 - 阶段1 | 大地 / 打击 | 1400/104/103/89/1/1 | 3.6 | AcidShambler |  |  |
| `MelvorBase:ShamblingBeastPhase2` | 跛行兽 - 阶段2 | 大地 / LongRange | 1400/1/1/89/138/1 | 3.3 | AcidShambler |  |  |
| `MelvorBase:SoulsmithCorruptor` | 炼魂师腐化者 | 水域 / Offensive | 1500/1/1/95/1/148 | 2.9 | PlagueTouch |  |  |
| `MelvorBase:BrambleSerpent` | 荆棘蛇 | 中立 / 格挡 | 1600/109/108/93/1/1 | 3.1 | Thornhide |  |  |
| `MelvorBase:TriHornedKracken` | 三角克拉肯 | 水域 / 戳刺 | 1700/105/105/90/1/1 | 4.0 | WaterDomain |  |  |
| `MelvorBase:LunarEntity` | 月之实体 | 中立 / 强力 | 1900/1/1/97/151/1 | 3.2 | MoonlightTouch |  |  |
| `MelvorBase:KrakentheDrownedOverlord` | 沉渊步枪手 | 水域 / Offensive | 1900/1/1/94/1/150 | 4.2 | Hivemind |  |  |
| `MelvorBase:Rassal` | 无赖 | 水域 / Offensive | 2500/1/1/99/1/154 | 2.8 | CrimsonEyes |  |  |
| `MelvorBase:MalformedBloodTitanPhase1` | 畸形血泰坦 - 阶段1 | 水域 / 打击 | 2800/115/116/99/1/1 | 3.8 | MalformedBloodTitan |  |  |
| `MelvorBase:MalformedBloodTitanPhase2` | 畸形血泰坦 - 阶段2 | 水域 / 强力 | 2800/1/1/99/154/1 | 3.8 | MalformedBloodTitan |  |  |
| `MelvorBase:MalformedBloodTitanPhase3` | 畸形血泰坦 - 阶段3 | 水域 / Offensive | 2800/1/1/99/1/154 | 3.8 | MalformedBloodTitan |  |  |

## 法术（Magic Spells）

| ID | 名称 | 法术书 | 元素 | 等级 | 符文消耗 | 效果/属性 |
|---|---|---|---|---|---|---|
| `MelvorBase:AirStrike` | 气之击 | StandardSpells | Air | 1 | 2× 大气符文, 心灵符文 | SpellMaxHit:25 |
| `MelvorBase:WaterStrike` | 水之击 | StandardSpells | Water | 5 | 2× 流水符文, 心灵符文 | SpellMaxHit:25 |
| `MelvorBase:EarthStrike` | 地之击 | StandardSpells | Earth | 10 | 2× 大地符文, 心灵符文 | SpellMaxHit:25 |
| `MelvorBase:FireStrike` | 炎之击 | StandardSpells | Fire | 15 | 2× 火焰符文, 心灵符文 | SpellMaxHit:25 |
| `MelvorBase:AirBolt` | 气之矢 | StandardSpells | Air | 20 | 3× 大气符文, 混沌符文 | SpellMaxHit:45 |
| `MelvorBase:WaterBolt` | 水之矢 | StandardSpells | Water | 22 | 3× 流水符文, 混沌符文 | SpellMaxHit:45 |
| `MelvorBase:EarthBolt` | 地之矢 | StandardSpells | Earth | 24 | 3× 大地符文, 混沌符文 | SpellMaxHit:45 |
| `MelvorBase:FireBolt` | 炎之矢 | StandardSpells | Fire | 26 | 3× 火焰符文, 混沌符文 | SpellMaxHit:45 |
| `MelvorBase:AirBlast` | 气爆 | StandardSpells | Air | 30 | 4× 大气符文, 2× 混沌符文 | SpellMaxHit:60 |
| `MelvorBase:WaterBlast` | 水爆 | StandardSpells | Water | 32 | 4× 流水符文, 2× 混沌符文 | SpellMaxHit:60 |
| `MelvorBase:EarthBlast` | 地爆 | StandardSpells | Earth | 34 | 4× 大地符文, 2× 混沌符文 | SpellMaxHit:60 |
| `MelvorBase:FireBlast` | 炎爆 | StandardSpells | Fire | 36 | 4× 火焰符文, 2× 混沌符文 | SpellMaxHit:60 |
| `MelvorBase:AirWave` | 气之波 | StandardSpells | Air | 40 | 5× 大气符文, 死亡符文 | SpellMaxHit:75 |
| `MelvorBase:WaterWave` | 水之波 | StandardSpells | Water | 42 | 5× 流水符文, 死亡符文 | SpellMaxHit:75 |
| `MelvorBase:EarthWave` | 地之波 | StandardSpells | Earth | 44 | 5× 大地符文, 死亡符文 | SpellMaxHit:75 |
| `MelvorBase:FireWave` | 炎之波 | StandardSpells | Fire | 46 | 5× 火焰符文, 死亡符文 | SpellMaxHit:75 |
| `MelvorBase:AirSurge` | 气之迸发 | StandardSpells | Air | 50 | 6× 大气符文, 2× 死亡符文 | SpellMaxHit:85 |
| `MelvorBase:WaterSurge` | 水之迸发 | StandardSpells | Water | 52 | 6× 流水符文, 2× 死亡符文 | SpellMaxHit:85 |
| `MelvorBase:EarthSurge` | 地之迸发 | StandardSpells | Earth | 54 | 6× 大地符文, 2× 死亡符文 | SpellMaxHit:85 |
| `MelvorBase:FireSurge` | 炎之迸发 | StandardSpells | Fire | 56 | 6× 火焰符文, 2× 死亡符文 | SpellMaxHit:85 |
| `MelvorBase:AirVortex` | 气之漩涡 | StandardSpells | Air | 60 | 7× 大气符文, 衰败符文 | SpellMaxHit:95 |
| `MelvorBase:WaterVortex` | 水之漩涡 | StandardSpells | Water | 62 | 7× 流水符文, 衰败符文 | SpellMaxHit:95 |
| `MelvorBase:EarthVortex` | 地之漩涡 | StandardSpells | Earth | 64 | 7× 大地符文, 衰败符文 | SpellMaxHit:95 |
| `MelvorBase:FireVortex` | 炎之漩涡 | StandardSpells | Fire | 66 | 7× 火焰符文, 衰败符文 | SpellMaxHit:95 |
| `MelvorBase:AirCrush` | 气之打击 | StandardSpells | Air | 70 | 8× 大气符文, 2× 衰败符文 | SpellMaxHit:110 |
| `MelvorBase:Gust` | 飓风 | AdvancedSpells | Air | 70 | 8× 大气符文, 2× 衰败符文 | SpellMaxHit:110 |
| `MelvorBase:Hypnosis` | 催眠 | AdvancedSpells | Water | 75 | 8× 流水符文, 2× 衰败符文 | SpellMaxHit:110 |
| `MelvorBase:StarBlast` | 星爆 | AstralSpells | Air | 75 | 4× 大气符文, 衰败符文, 星象符文 | SpellMaxHit:110 |
| `MelvorBase:WaterCrush` | 水之打击 | StandardSpells | Water | 75 | 8× 流水符文, 2× 衰败符文 | SpellMaxHit:110 |
| `MelvorBase:MoonRay` | 月光射线 | AstralSpells | Water | 79 | 4× 流水符文, 衰败符文, 星象符文 | SpellMaxHit:110 |
| `MelvorBase:EarthCrush` | 地之打击 | StandardSpells | Earth | 80 | 8× 大地符文, 2× 衰败符文 | SpellMaxHit:110 |
| `MelvorBase:SandBurial` | 沙葬 | AdvancedSpells | Earth | 80 | 8× 大地符文, 2× 衰败符文 | SpellMaxHit:110 |
| `MelvorBase:MoonShatter` | 月光碎击 | AstralSpells | Earth | 83 | 4× 大地符文, 衰败符文, 星象符文 | SpellMaxHit:110 |
| `MelvorBase:FireCrush` | 炎之打击 | StandardSpells | Fire | 85 | 8× 火焰符文, 2× 衰败符文 | SpellMaxHit:110 |
| `MelvorBase:BlackFlameblast` | 黑火炎爆 | AdvancedSpells | Fire | 85 | 8× 火焰符文, 2× 衰败符文 | SpellMaxHit:110 |
| `MelvorBase:FireballRain` | 火球雨 | AstralSpells | Fire | 87 | 4× 火焰符文, 衰败符文, 星象符文 | SpellMaxHit:110 |
| `MelvorBase:Starfall` | 星落 | AstralSpells | Air | 90 | 4× 大气符文, 灵魂符文, 星象符文 | SpellMaxHit:120 |
| `MelvorBase:AirTorrent` | 气之湍流 | StandardSpells | Air | 90 | 9× 大气符文, 鲜血符文 | SpellMaxHit:120 |
| `MelvorBase:LightningShock` | 雷击 | AdvancedSpells | Air | 90 | 9× 大气符文, 灵魂符文 | SpellMaxHit:120 |
| `MelvorBase:Nightwave` | 夜之涌潮 | AstralSpells | Water | 92 | 4× 流水符文, 灵魂符文, 星象符文 | SpellMaxHit:120 |
| `MelvorBase:WaterTorrent` | 水之湍流 | StandardSpells | Water | 92 | 9× 流水符文, 鲜血符文 | SpellMaxHit:120 |
| `MelvorBase:SanguineVortex` | 猩红漩涡 | AdvancedSpells | Water | 92 | 9× 流水符文, 灵魂符文 | SpellMaxHit:120 |
| `MelvorBase:EarthTorrent` | 地之湍流 | StandardSpells | Earth | 94 | 9× 大地符文, 鲜血符文 | SpellMaxHit:120 |
| `MelvorBase:BoulderBlast` | 巨石冲击 | AdvancedSpells | Earth | 94 | 9× 大地符文, 灵魂符文 | SpellMaxHit:120 |
| `MelvorBase:MeteorShower` | 陨石雨 | AstralSpells | Earth | 95 | 4× 大地符文, 灵魂符文, 星象符文 | SpellMaxHit:120 |
| `MelvorBase:FireTorrent` | 炎之湍流 | StandardSpells | Fire | 96 | 9× 火焰符文, 鲜血符文 | SpellMaxHit:120 |
| `MelvorBase:DracolithFlameburst` | 龙纹岩炎爆 | AdvancedSpells | Fire | 96 | 9× 火焰符文, 灵魂符文 | SpellMaxHit:120 |
| `MelvorBase:Nova` | 超新星 | AstralSpells | Fire | 97 | 4× 火焰符文, 灵魂符文, 星象符文 | SpellMaxHit:120 |

## 魔法附魔（Imbuements）

| ID | 名称 | 元素 | 等级 | 符文消耗 | 附魔效果 |
|---|---|---|---|---|---|
| `MelvorBase:SuffocateI` | 窒息I | Air | 30 | 大气符文, 躯体符文 | Effect:10% Suffocate@OnAttack |
| `MelvorBase:DrenchI` | 潮湿I | Water | 32 | 流水符文, 躯体符文 | Effect:10% Drenched@OnAttack |
| `MelvorBase:FractureI` | 断裂I | Earth | 34 | 大地符文, 躯体符文 | Effect:10% Fracture@OnAttack |
| `MelvorBase:BurnI` | 燃烧I | Fire | 36 | 火焰符文, 躯体符文 | Effect:4% Burn@OnAttack |
| `MelvorBase:SuffocateII` | 窒息II | Air | 50 | 大气符文, 2× 躯体符文 | Effect:20% Suffocate@OnAttack |
| `MelvorBase:DrenchII` | 潮湿II | Water | 52 | 流水符文, 2× 躯体符文 | Effect:20% Drenched@OnAttack |
| `MelvorBase:FractureII` | 断裂II | Earth | 54 | 大地符文, 2× 躯体符文 | Effect:20% Fracture@OnAttack |
| `MelvorBase:BurnII` | 燃烧II | Fire | 57 | 火焰符文, 2× 躯体符文 | Effect:8% Burn@OnAttack |
| `MelvorBase:SuffocateIII` | 窒息III | Air | 75 | 大气符文, 2× 躯体符文, 衰败符文 | Effect:30% Suffocate@OnAttack |
| `MelvorBase:DrenchIII` | 潮湿III | Water | 77 | 流水符文, 2× 躯体符文, 衰败符文 | Effect:30% Drenched@OnAttack |
| `MelvorBase:FractureIII` | 断裂III | Earth | 81 | 大地符文, 2× 躯体符文, 衰败符文 | Effect:30% Fracture@OnAttack |
| `MelvorBase:BurnIII` | 燃烧III | Fire | 86 | 火焰符文, 2× 躯体符文, 衰败符文 | Effect:12% Burn@OnAttack |
| `MelvorBase:SuffocateIV` | 窒息IV | Air | 90 | 大气符文, 3× 躯体符文, 2× 灵魂符文 | Effect:40% Suffocate@OnAttack |
| `MelvorBase:DrenchIV` | 潮湿IV | Water | 92 | 流水符文, 3× 躯体符文, 2× 灵魂符文 | Effect:40% Drenched@OnAttack |
| `MelvorBase:FractureIV` | 断裂IV | Earth | 94 | 大地符文, 3× 躯体符文, 2× 灵魂符文 | Effect:40% Fracture@OnAttack |
| `MelvorBase:BurnIV` | 燃烧IV | Fire | 97 | 火焰符文, 3× 躯体符文, 2× 灵魂符文 | Effect:15% Burn@OnAttack |
| `MelvorBase:AsphyxiateI` | 缺氧I | Air | 100 | 2× 大气符文, 躯体符文 | Effect:10% Asphyxiate@OnAttack |
| `MelvorBase:FloodI` | 淹没I | Water | 101 | 2× 流水符文, 躯体符文 | Effect:10% Flooded@OnAttack |
| `MelvorBase:ShatterI` | 破碎I | Earth | 102 | 2× 大地符文, 躯体符文 | Effect:10% Shatter@OnAttack |
| `MelvorBase:ScorchI` | 灼烧I | Fire | 103 | 2× 火焰符文, 躯体符文 | Effect:4% Scorch@OnAttack |
| `MelvorBase:AsphyxiateII` | 缺氧II | Air | 105 | 3× 大气符文, 2× 躯体符文 | Effect:20% Asphyxiate@OnAttack |
| `MelvorBase:FloodII` | 淹没II | Water | 106 | 3× 流水符文, 2× 躯体符文 | Effect:20% Flooded@OnAttack |
| `MelvorBase:ShatterII` | 破碎II | Earth | 107 | 3× 大地符文, 2× 躯体符文 | Effect:20% Shatter@OnAttack |
| `MelvorBase:ScorchII` | 灼烧II | Fire | 108 | 3× 火焰符文, 2× 躯体符文 | Effect:8% Scorch@OnAttack |
| `MelvorBase:AsphyxiateIII` | 缺氧III | Air | 110 | 4× 大气符文, 2× 躯体符文, 灵魂符文 | Effect:30% Asphyxiate@OnAttack |
| `MelvorBase:FloodIII` | 淹没III | Water | 111 | 4× 流水符文, 2× 躯体符文, 灵魂符文 | Effect:30% Flooded@OnAttack |
| `MelvorBase:ShatterIII` | 破碎III | Earth | 112 | 4× 大地符文, 2× 躯体符文, 灵魂符文 | Effect:30% Shatter@OnAttack |
| `MelvorBase:ScorchIII` | 灼烧III | Fire | 113 | 4× 火焰符文, 2× 躯体符文, 灵魂符文 | Effect:12% Scorch@OnAttack |
| `MelvorBase:AsphyxiateIV` | 缺氧IV | Air | 115 | 5× 大气符文, 3× 躯体符文, 2× 灵魂符文 | Effect:40% Asphyxiate@OnAttack |
| `MelvorBase:FloodIV` | 淹没IV | Water | 116 | 5× 流水符文, 3× 躯体符文, 2× 灵魂符文 | Effect:40% Flooded@OnAttack |
| `MelvorBase:ShatterIV` | 破碎IV | Earth | 117 | 5× 大地符文, 3× 躯体符文, 2× 灵魂符文 | Effect:40% Shatter@OnAttack |
| `MelvorBase:ScorchIV` | 灼烧IV | Fire | 118 | 5× 火焰符文, 3× 躯体符文, 2× 灵魂符文 | Effect:15% Scorch@OnAttack |

## 祝祭（Prayers）

| ID | 名称 | 槽位 | 消耗 | 需求 | 加成 |
|---|---|---|---|---|---|
| `MelvorBase:Guard` | 守卫 | CombatPrayer | 1 PrayerPoints | 祝祭 Lv.1 | Combat.FlatCombatStatValue(StabDefenceBonus) +10, Combat.FlatCombatStatValue(SlashDefenceBonus) +10, Combat.FlatCombatStatValue(BlockDefenceBonus) +10, Combat.FlatCombatStatValue(CrushDefenceBonus) +10 |
| `MelvorBase:Evade` | 躲避 | CombatPrayer | 1 PrayerPoints | 祝祭 Lv.2 | Combat.FlatCombatStatValue(AccurateDefenceBonus) +15, Combat.FlatCombatStatValue(PowerfulDefenceBonus) +15, Combat.FlatCombatStatValue(LongRangeDefenceBonus) +15 |
| `MelvorBase:Protect` | 防护 | CombatPrayer | 1 PrayerPoints | 祝祭 Lv.3 | Combat.FlatCombatStatValue(OffensiveDefenceBonus) +20, Combat.FlatCombatStatValue(DefensiveDefenceBonus) +20 |
| `MelvorBase:Strength` | 力量 | CombatPrayer | 1 PrayerPoints | 祝祭 Lv.6 | Combat.PercentMaxHit(Melee) +3.0%, Combat.FlatCombatStatValue(StabAttackBonus) +5, Combat.FlatCombatStatValue(SlashAttackBonus) +5, Combat.FlatCombatStatValue(BlockAttackBonus) +5, Combat.FlatCombatStatValue(CrushAttackBonus) +5 |
| `MelvorBase:Power` | 力量 | CombatPrayer | 1 PrayerPoints | 祝祭 Lv.8 | Combat.PercentMaxHit(Ranged) +3.0%, Combat.FlatCombatStatValue(AccurateAttackBonus) +5, Combat.FlatCombatStatValue(PowerfulAttackBonus) +5, Combat.FlatCombatStatValue(LongRangeAttackBonus) +5 |
| `MelvorBase:Will` | 意志 | CombatPrayer | 1 PrayerPoints | 祝祭 Lv.10 | Combat.PercentMaxHit(Magic) +3.0%, Combat.FlatCombatStatValue(OffensiveAttackBonus) +5, Combat.FlatCombatStatValue(DefensiveAttackBonus) +5 |
| `MelvorBase:PiercingGuard` | 穿透守护 | CombatPrayer | 1 PrayerPoints | 祝祭 Lv.13 | Combat.PercentAccuracyRating +10.0%, Combat.FlatPowerRating +84 |
| `MelvorBase:ProtectItem` | 防护物品 | CombatPrayer | 4 PrayerPoints | 祝祭 Lv.16 | Combat.NoDeathPenalty +1 |
| `MelvorBase:ToughSkin` | 坚韧之肤 | CombatPrayer | 3 PrayerPoints | 祝祭 Lv.20 | Combat.AvoidanceChance(Bleed) +15.0%, Combat.AvoidanceChance(Burn) +15.0%, Combat.AvoidanceChance(Sting) +15.0%, Combat.AvoidanceChance(Poison) +15.0% |
| `MelvorBase:SteelSkin` | 钢铁之肤 | CombatPrayer | 3 PrayerPoints | 祝祭 Lv.24 | Combat.FlatCombatStatValue(StabDefenceBonus) +75, Combat.FlatCombatStatValue(SlashDefenceBonus) +75, Combat.FlatCombatStatValue(BlockDefenceBonus) +75, Combat.FlatCombatStatValue(CrushDefenceBonus) +40, Combat.FlatProtectionRating(Normal) +30 |
| `MelvorBase:Swiftness` | 迅捷 | CombatPrayer | 3 PrayerPoints | 祝祭 Lv.26 | Combat.FlatCombatStatValue(AccurateDefenceBonus) +80, Combat.FlatCombatStatValue(PowerfulDefenceBonus) +80, Combat.FlatCombatStatValue(LongRangeDefenceBonus) +80, Combat.FlatProtectionRating(Normal) +30 |
| `MelvorBase:Ward` | 守卫 | CombatPrayer | 3 PrayerPoints | 祝祭 Lv.28 | Combat.FlatCombatStatValue(OffensiveDefenceBonus) +85, Combat.FlatCombatStatValue(DefensiveDefenceBonus) +85, Combat.FlatProtectionRating(Normal) +30 |
| `MelvorBase:PowerfulStrength` | 强大力量 | CombatPrayer | 4 PrayerPoints | 祝祭 Lv.32 | Combat.PercentMaxHit(Melee) +5.0%, Combat.FlatCombatStatValue(StabAttackBonus) +15, Combat.FlatCombatStatValue(SlashAttackBonus) +15, Combat.FlatCombatStatValue(BlockAttackBonus) +15, Combat.FlatCombatStatValue(CrushAttackBonus) +15, Effect:5% Stun@OnAttack |
| `MelvorBase:BroadPrecision` | 广域精准 | CombatPrayer | 4 PrayerPoints | 祝祭 Lv.34 | Combat.PercentMaxHit(Ranged) +5.0%, Combat.FlatCombatStatValue(AccurateAttackBonus) +15, Combat.FlatCombatStatValue(PowerfulAttackBonus) +15, Combat.FlatCombatStatValue(LongRangeAttackBonus) +15, Effect:5% Stun@OnAttack |
| `MelvorBase:ElementalLore` | 元素学识 | CombatPrayer | 4 PrayerPoints | 祝祭 Lv.36 | Combat.PercentMaxHit(Magic) +5.0%, Combat.FlatCombatStatValue(OffensiveAttackBonus) +15, Combat.FlatCombatStatValue(DefensiveAttackBonus) +15, Effect:5% Stun@OnAttack |
| `MelvorBase:PiercingLight` | 穿透之光 | CombatPrayer | 3 PrayerPoints | 祝祭 Lv.41 | Combat.PercentAccuracyRating +15.0%, Combat.FlatPowerRating +252 |
| `MelvorBase:UnyieldingSpirit` | 不屈精神 | CombatPrayer | 5 PrayerPoints | 祝祭 Lv.44 | Combat.PercentAttackInterval -2.0%, Combat.AvoidanceChance(Stun) +10.0%, Combat.AvoidanceChance(Sleep) +10.0% |
| `MelvorBase:Guidance` | 导航 | CombatPrayer | 5 PrayerPoints | 祝祭 Lv.48 | Combat.MinHitBasedOnMaxHit +0.03, Combat.FlatCriticalHitChance +3.0% |
| `MelvorBase:Battleharden` | 久经沙场 | CombatPrayer | 6 PrayerPoints | 祝祭 Lv.52 | Combat.AvoidanceChance(Stun) +25.0% |
| `MelvorBase:Vigilance` | 警觉 | CombatPrayer | 5 PrayerPoints | 祝祭 Lv.56 | Combat.FlatCombatStatValue(StabDefenceBonus) +100, Combat.FlatCombatStatValue(SlashDefenceBonus) +100, Combat.FlatCombatStatValue(BlockDefenceBonus) +100, Combat.FlatCombatStatValue(CrushDefenceBonus) +100, Combat.FlatProtectionRating(Normal) +60 |
| `MelvorBase:Elusion` | 逃避 | CombatPrayer | 5 PrayerPoints | 祝祭 Lv.58 | Combat.FlatCombatStatValue(AccurateDefenceBonus) +150, Combat.FlatCombatStatValue(PowerfulDefenceBonus) +150, Combat.FlatCombatStatValue(LongRangeDefenceBonus) +150, Combat.FlatProtectionRating(Normal) +60 |
| `MelvorBase:Barrier` | 屏障 | CombatPrayer | 5 PrayerPoints | 祝祭 Lv.60 | Combat.FlatCombatStatValue(OffensiveDefenceBonus) +200, Combat.FlatCombatStatValue(DefensiveDefenceBonus) +200, Combat.FlatProtectionRating(Normal) +60 |
| `MelvorBase:Chivalry` | 骑士精神 | CombatPrayer | 7 PrayerPoints | 祝祭 Lv.63 | Combat.PercentMaxHit(Melee) +8.0%, Combat.FlatCriticalHitChance +5.0%, Combat.FlatCombatStatValue(StabAttackBonus) +25, Combat.FlatCombatStatValue(SlashAttackBonus) +25, Combat.FlatCombatStatValue(BlockAttackBonus) +25, Combat.FlatCombatStatValue(CrushAttackBonus) +25 |
| `MelvorBase:Deadeye` | 死射 | CombatPrayer | 7 PrayerPoints | 祝祭 Lv.65 | Combat.PercentMaxHit(Ranged) +8.0%, Combat.FlatCriticalHitChance +5.0%, Combat.FlatCombatStatValue(AccurateAttackBonus) +25, Combat.FlatCombatStatValue(PowerfulAttackBonus) +25, Combat.FlatCombatStatValue(LongRangeAttackBonus) +25 |
| `MelvorBase:Empowerment` | 赋能 | CombatPrayer | 7 PrayerPoints | 祝祭 Lv.67 | Combat.PercentMaxHit(Magic) +8.0%, Combat.FlatCriticalHitChance +5.0%, Combat.FlatCombatStatValue(OffensiveAttackBonus) +25, Combat.FlatCombatStatValue(DefensiveAttackBonus) +25 |
| `MelvorBase:Retribution` | 报应 | CombatPrayer | 8 PrayerPoints | 祝祭 Lv.72 | Combat.PercentAttackReflect +1.0% |
| `MelvorBase:Stoic` | 禁欲 | CombatPrayer | 7 PrayerPoints | 祝祭 Lv.75 | Combat.AvoidanceChance(Bleed) +25.0%, Combat.AvoidanceChance(Burn) +25.0%, Combat.AvoidanceChance(Sting) +25.0%, Combat.AvoidanceChance(Poison) +25.0% |
| `MelvorBase:Radiance` | 光辉 | CombatPrayer | 4 PrayerPoints | 祝祭 Lv.80, 星象学 Lv.80, 星象学观测 海登的星象领悟 1 次 | Combat.FlatLight +10 |
| `MelvorBase:Rally` | 团结 | CombatPrayer | 6 PrayerPoints | 祝祭 Lv.80 | Combat.MinHitBasedOnMaxHit +0.05, Combat.PercentAccuracyRating +10.0%, Combat.PercentEvasionRating +10.0% |
| `MelvorBase:Dispersion` | 弥散 | CombatPrayer | 7 PrayerPoints | 祝祭 Lv.82, 星象学 Lv.82, 星象学观测 海登的星象领悟 1 次 | Combat.MinHitBasedOnMaxHit +0.04, Combat.DoubleWardDamageChance +12.0% |
| `MelvorBase:Awakening` | 苏醒 | CombatPrayer | 9 PrayerPoints | 祝祭 Lv.84 | Combat.AvoidanceChance(Sleep) +25.0% |
| `MelvorBase:Penance` | 忏悔 | CombatPrayer | 7 PrayerPoints | 祝祭 Lv.85, 星象学 Lv.85, 星象学观测 海登的星象领悟 1 次 | Combat.PercentMaxHit +6.0%, Combat.FlatCombatStatValue(Armour) -20 |
| `MelvorBase:Piety` | 虔诚 | CombatPrayer | 9 PrayerPoints | 祝祭 Lv.87 | Combat.PercentMaxHit(Melee) +12.0%, Combat.FlatPowerRating(Melee,Normal) +420, Combat.FlatCombatStatValue(StabAttackBonus) +35, Combat.FlatCombatStatValue(SlashAttackBonus) +35, Combat.FlatCombatStatValue(BlockAttackBonus) +35, Combat.FlatCombatStatValue(CrushAttackBonus) +35 |
| `MelvorBase:Solstice` | 至点 | CombatPrayer | 4 PrayerPoints | 祝祭 Lv.88, 星象学 Lv.88, 星象学观测 海登的星象领悟 1 次 | Combat.AvoidanceChance(Starblight) +40.0% |
| `MelvorBase:Rigour` | 缜密 | CombatPrayer | 9 PrayerPoints | 祝祭 Lv.89 | Combat.PercentMaxHit(Ranged) +12.0%, Combat.FlatPowerRating(Ranged,Normal) +420, Combat.FlatCombatStatValue(AccurateAttackBonus) +35, Combat.FlatCombatStatValue(PowerfulAttackBonus) +35, Combat.FlatCombatStatValue(LongRangeAttackBonus) +35 |
| `MelvorBase:Augury` | 全知 | CombatPrayer | 9 PrayerPoints | 祝祭 Lv.91 | Combat.PercentMaxHit(Magic) +12.0%, Combat.FlatPowerRating(Magic,Normal) +420, Combat.FlatCombatStatValue(OffensiveAttackBonus) +35, Combat.FlatCombatStatValue(DefensiveAttackBonus) +35 |
| `MelvorBase:Zenith` | 天顶 | CombatPrayer | 6 PrayerPoints | 祝祭 Lv.92, 星象学 Lv.92, 星象学观测 海登的星象领悟 1 次 | Combat.FlatCombatStatValue(Armour) +20 |
| `MelvorBase:Defiance` | 反抗 | CombatPrayer | 6 PrayerPoints | 祝祭 Lv.94 | Combat.FlatProtectionRating(Normal) +90 |
| `MelvorBase:Inhibitance` | 压制 | CombatPrayer | 1 PrayerPoints | 祝祭 Lv.95 | Combat.AvoidanceChance(Melding) +1 |
| `MelvorBase:Revelation` | 启示 | CombatPrayer | 9 PrayerPoints | 祝祭 Lv.95, 星象学 Lv.95, 星象学观测 海登的星象领悟 1 次 | Combat.FlatHitChance +7.0% |
| `MelvorBase:Faith` | 信仰 | CombatPrayer | 10 PrayerPoints | 祝祭 Lv.97 | Combat.FlatCriticalHitChance +10.0%, Combat.FlatCriticalHitMultiplier +25.0% |

## 战斗被动（Combat Passives）

| ID | 名称 | 效果 |
|---|---|---|
| `MelvorBase:Slime` | 史莱姆 | Effect:Rejuvenate@AtStartOfFight |
| `MelvorBase:Stinger` | 蛰刺者 | Effect:30% Sting@OnAttack |
| `MelvorBase:Ensnare` | 设陷阱 | Effect:25% Ensnared@OnAttack |
| `MelvorBase:Sharp` | 锐利 | Effect:5% Bleed@OnAttack |
| `MelvorBase:Treant` | 树人 | Effect:10% Stun@OnAttack |
| `MelvorBase:BurningBody` | 燃烧背心 | Effect:30% Burn@OnAttack, Effect:30% Burn@WhenAttacked |
| `MelvorBase:Poisonous` | 剧毒 | Combat.AvoidanceChance(Poison) +90.0%, Effect:50% Poison@OnAttack |
| `MelvorBase:Spider` | 蜘蛛 | Effect:30% Poison@OnAttack, Effect:30% Ensnared@OnAttack |
| `MelvorBase:Wyvern` | 亚龙 | Effect:5% Staggered@OnAttack, Effect:Guarded@WhenAttacked |
| `MelvorBase:Spirit` | 精魂 | Effect:30% Evasive@WhenAttacked |
| `MelvorBase:Bleed25` | 流血打击 | Effect:25% Bleed@OnAttack |
| `MelvorBase:Dragonscales` | 龙鳞 | Combat.AvoidanceChance(Burn) +1 |
| `MelvorBase:Explosive` | 爆炸 | Effect:Explosive@OnDeath |
| `MelvorBase:SandCovered` | 覆沙 | Effect:Blind@WhenAttacked |
| `MelvorBase:BlackDragon` | 黑龙 | Combat.AvoidanceChance(Burn) +1, Effect:25% Scorch@WhenAttacked |
| `MelvorBase:RangedVulnerable` | 远程脆弱 | Combat.ImmunityFrom(Melee) +1, Combat.ImmunityFrom(Magic) +1 |
| `MelvorBase:Hivemind` | 母巢 | Effect:Hivemind@OnAttack |
| `MelvorBase:BloodCirculation` | 血液循环 | Combat.AvoidanceChance(Bleed) +75.0%, Effect:25% Bleed@OnAttack |
| `MelvorBase:Petrify` | 石化 | Effect:15% Stun@AtStartOfFight |
| `MelvorBase:ShiftingSands` | 流沙 | Effect:10% Blinded@OnAttack, Effect:10% Exposed@OnAttack, Effect:10% Ensnared@OnAttack, Effect:10% Guarded@OnAttack |
| `MelvorBase:Hypnotic` | 催眠 | Effect:10% Sleep@OnAttack |
| `MelvorBase:Sandstorm` | 沙尘暴 | Effect:Sandstorm@OnAttack, Effect:Blinded@OnAttack |
| `MelvorBase:Gemscales` | 宝石鳞片 | Combat.AvoidanceChance(Burn) +1 |
| `MelvorBase:StormWrapped` | 风暴裹挟 | Effect:20% Stun@OnAttack, Effect:20% Stun@WhenAttacked |
| `MelvorBase:Rage` | 暴怒 | Effect:Rage@WhenAttacked |
| `MelvorBase:Dracolith` | 龙纹岩 | Combat.AvoidanceChance(Burn) +1, Effect:30% Burn@WhenAttacked |
| `MelvorBase:Desert` | 沙漠 | Effect:DesertHeat@AtStartOfFight |
| `MelvorBase:RangedMagicImmunity` | 远程和魔法免疫 | Combat.ImmunityFrom(Ranged) +1, Combat.ImmunityFrom(Magic) +1 |
| `MelvorBase:Starblighted` | 星蚀 | Effect:10% Starblight@OnAttack |
| `MelvorBase:Windmaker` | 造风者 | Effect:25% Haste@WhenAttacked, Effect:25% Slowed@WhenAttacked |
| `MelvorBase:OverwhelmingStrength` | 千钧之力 | Combat.MinHitBasedOnMaxHit +0.3 |
| `MelvorBase:ThornBody` | 棘刺之躯 | Combat.PercentAttackReflect +25.0% |
| `MelvorBase:ShockTrap` | 震慑陷阱 | Effect:25% Stun@WhenAttacked, Effect:25% Ensnared@OnAttack |
| `MelvorBase:FleshMending` | 血肉愈合 | Effect:FleshMending@AtStartOfFight, Effect:40% Bleed@OnAttack |
| `MelvorBase:DwarvenPride` | 矮人荣耀 | Effect:DwarvenPride@WhenAttacked |
| `MelvorBase:SmokeBody` | 烟霭背心 | Effect:SmokeBody@WhenAttacked |
| `MelvorBase:InnerFlame` | 心灵之火 | Effect:BurningFlame@OnAttack, Effect:50% Burn@OnAttack |
| `MelvorBase:AcidShambler` | 酸液跛行者 | Combat.EffectLifesteal(Poison) +1.0%, Combat.AvoidanceChance(Sting) +75.0%, Combat.AvoidanceChance(Poison) +75.0%, Effect:AcidBurn@OnAttack, Effect:15% AcidBurns@OnAttack |
| `MelvorBase:WaterDomain` | 流水领域 | Effect:40% Slowed@OnAttack, Effect:40% Haste@OnAttack |
| `MelvorBase:Thornhide` | 荆棘之皮 | Combat.PercentAttackReflect +40.0% |
| `MelvorBase:PlagueTouch` | 瘟疫之触 | Effect:PlagueTouch@OnAttack |
| `MelvorBase:MoonlightTouch` | 月光之触 | Effect:5% Starblighted@OnAttack, Effect:5% Sleep@OnAttack |
| `MelvorBase:CrimsonEyes` | 血红之眼 | Combat.EffectLifesteal(Bleed) +1.0%, Combat.AvoidanceChance(Stun) +75.0%, Combat.AvoidanceChance(Sleep) +75.0%, Combat.AvoidanceChance(Bleed) +75.0%, Effect:15% Accurate@OnAttack, Effect:15% Evasive@OnAttack, Effect:15% Haste@OnAttack |
| `MelvorBase:MalformedBloodTitan` | 畸形血泰坦 | Combat.MinHitBasedOnMaxHit +0.3, Combat.EffectLifesteal(Bleed) +1.0%, Combat.AvoidanceChance(Stun) +75.0%, Combat.AvoidanceChance(Sleep) +75.0%, Combat.AvoidanceChance(Bleed) +75.0%, Effect:25% Exposed@OnAttack, Effect:Malformed@AtStartOfFight |
| `MelvorBase:SiltBurns` | 淤泥灼烧 | Effect:30% SiltBurns@OnAttack |
| `MelvorBase:WindRider` | 驭风者 | Effect:WindRider@OnAttack |
| `MelvorBase:Hopper` | 跃行者 | Effect:50% Haste@OnAttack, Effect:50% Evasive@OnAttack |
| `MelvorBase:Unwavering` | 坚定 | Combat.AvoidanceChance(Stun) +1, Combat.AvoidanceChance(Staggered) +1 |
| `MelvorBase:MeleeVulnerable` | 近战脆弱 | Combat.ImmunityFrom(Ranged) +1, Combat.ImmunityFrom(Magic) +1 |
| `MelvorBase:MagicVulnerable` | 魔法脆弱 | Combat.ImmunityFrom(Melee) +1, Combat.ImmunityFrom(Ranged) +1 |
| `MelvorBase:CorruptingTouch` | 腐化之触 | Effect:20% Blinded@OnAttack, Effect:20% Exposed@OnAttack, Effect:20% Slowed@OnAttack |

## 屠杀者大师（Slayer Masters）

| ID | 名称 | 基础任务数 | 刷新费用 | 区域 | 解锁需求 |
|---|---|---|---|---|---|
| `MelvorBase:Kuren` | 库伦 | 15 | 250 屠杀者硬币 | GolbinForest, CorruptedFarmlands |  |
| `MelvorBase:Allevia` | 阿莱维娅 | 25 | 750 屠杀者硬币 | SlimeForest | 屠杀者 Lv.10 |
| `MelvorBase:Satsgar` | 萨茨加 | 35 | 1500 屠杀者硬币 | GreenMangroves | 屠杀者 Lv.20 |
| `MelvorBase:Fells` | 菲尔斯 | 45 | 2500 屠杀者硬币 | StingingNest, ToxicBog | 屠杀者 Lv.30 |
| `MelvorBase:Galan` | 加兰 | 55 | 3500 屠杀者硬币 | ToweringDivide | 屠杀者 Lv.40 |
| `MelvorBase:Hans` | 汉斯 | 65 | 5000 屠杀者硬币 | DragonsPass, BlackstoneBasin | 屠杀者 Lv.50 |
| `MelvorBase:Feriken` | 费里肯 | 80 | 7500 屠杀者硬币 | DesertPlains, GlowingDepths | 屠杀者 Lv.60 |
| `MelvorBase:Telbran` | 特尔布兰 | 90 | 10000 屠杀者硬币 | GemstonePinnacles, WindyPlains | 屠杀者 Lv.75 |
| `MelvorBase:Mariabelle` | 玛莉亚贝尔 | 110 | 15000 屠杀者硬币 | Bloodlands | 屠杀者 Lv.90 |
| `MelvorBase:Zaos` | 泽奥斯 | 125 | 25000 屠杀者硬币 | ShipwreckIsles, DrownedAbyss | 屠杀者 Lv.95 |
