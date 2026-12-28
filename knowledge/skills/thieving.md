# 扒窃（Thieving）

> 实体 ID：`MelvorBase:Thieving` | 组件：`Action` | 目标：44 | 干扰装置：36
> **死亡风险提醒**：扒窃失败会承受 `Damage` 伤害（Max Hit）并进入眩晕！规划时务必对比当前 Max HP 与 Auto-Eat 阈值，必要时开启 `safety.proactive_eat: true`。

## 扒窃目标（Targets）

| ID | 名称 | 类型 | 地点 | 等级 | 经验 | 间隔(s) | 阶段 | 警觉/最大伤害 | 金币 | 战利品 |
|---|---|---|---|---|---|---|---|---|---|---|
| `MelvorBase:Citizen` | 公民 | NPC | LowtownDistrict | 1 | 7 | 3.0 | 1 | 32/25 | 3-12 | C:石头,面包 R:柠檬,黄宝石银戒指 |
| `MelvorBase:Thug` | 恶棍 | NPC | LowtownDistrict | 5 | 9 | 3.0 | 1 | 40/32 | 3-13 | C:皮革靴,皮革护腕,皮革兜帽,皮革长裤… R:银锭,黄宝石银护符,蒙面恶棍 |
| `MelvorBase:LockedThugChest` | 上锁的恶棍宝箱 | Chest | LowtownDistrict | 10 | 38 | 8.0 | 1 | 203/45 | 4-16 | C:未加工的黄宝石,银锭,铁制匕首,硬质皮革靴… R:硬质皮革兜帽,黄宝石金戒指,恶棍袖章,半把恶棍宝箱钥匙（b） |
| `MelvorBase:CookingStall` | 熟食摊 | Stall | SeashadePort | 12 | 10 | 6.0 | 1 | 60/37 | 0-0 | C:小麦,面包,面粉,牛奶… |
| `MelvorBase:ThugChief` | 恶棍头目 | NPC | LowtownDistrict | 15 | 13 | 3.0 | 1 | 120/52 | 5-21 | C:铜制手套,铜制头盔,铜制大锤,铜制胸甲… R:铁制大锤,恶棍头目戒指,半把恶棍宝箱钥匙（a） |
| `MelvorBase:Craftsman` | 工匠 | NPC | SeashadePort | 17 | 14 | 3.0 | 1 | 124/57 | 6-24 | C:陶土,一桶沙,一桶水,药瓶包… R:无动力球体,空提灯,手艺人的单片眼镜 |
| `MelvorBase:Fisherman` | 渔夫 | NPC | SeashadePort | 20 | 17 | 3.0 | 1 | 177/62 | 6-28 | C:基础诱饵,生虾,生沙丁鱼,生鲱鱼… R:生鲑鱼,生龙虾,渔夫的雨披 |
| `MelvorBase:Farmer` | 农夫 | NPC | FarmersMarket | 25 | 19 | 3.0 | 1 | 185/72 | 7-38 | C:土豆,洋葱,生菜,小麦… R:玉米,草帽,半把牧场主宝箱钥匙（a） |
| `MelvorBase:WizardScholar` | 巫师学者 | NPC | MageTower | 28 | 20 | 3.0 | 1 | 189/80 | 8-44 | C:大气符文,流水符文,心灵符文,大气法杖… R:流水巫师靴,大气符文,流水符文,失落之子的魔杖（收藏品） |
| `MelvorBase:Chef` | 大厨 | NPC | SeashadePort | 30 | 22 | 3.0 | 1 | 238/82 | 8-49 | C:面包,牛肉,鸡肉三明治,香蕉煎饼… R:苹果馅饼,鲑鱼寿司,厨师帽子 |
| `MelvorBase:CapitalGuard` | 都城守卫 | NPC | Quests | 32 | 17 | 3.0 | 1 | 414/100 | 11-85 | R:被没收的访客通行证 |
| `MelvorBase:LockedRanchersChest` | 上锁的牧场主宝箱 | Chest | FarmersMarket | 33 | 74 | 8.0 | 1 | 480/97 | 9-57 | C:羽毛,牛皮,羊毛,丝线… R:马鹿皮,马鹿角,牧场主腰带,半把牧场主宝箱钥匙（b） |
| `MelvorBase:Bandit` | 强盗 | NPC | BanditEncampment | 33 | 22 | 3.0 | 1 | 243/90 | 9-57 | C:橡木弓,铆钉皮革盾牌,锁子甲兜帽,钢制十字弩… R:秘银双手十字弩,锁子甲长裤,强盗手套 |
| `MelvorBase:MarketSeedStall` | 集市种子摊 | Stall | FarmersMarket | 35 | 20 | 6.0 | 1 | 164/67 | 0-0 | C:土豆种子,洋葱种子,生菜种子,小麦种子… R:香蕉树种子,苹果树种子,樱桃树种子 |
| `MelvorBase:Astrologer` | 占星师 | NPC | MageTower | 36 | 25 | 3.0 | 1 | 248/95 | 10-66 | C:星尘,魔法尘,月光鲦鱼,大地符文… R:星象符文,金色星尘,星盘 |
| `MelvorBase:Herbalist` | 草药师 | NPC | FarmersMarket | 38 | 25 | 3.0 | 1 | 251/100 | 10-72 | C:伐木药水P1-A,钓鱼药水P1-A,采矿药水P1-A,伐木药水P2-A… R:斯波里尔草种子,臼和杵 |
| `MelvorBase:BanditFletcher` | 强盗弓匠 | NPC | BanditEncampment | 42 | 30 | 3.0 | 1 | 349/107 | 11-85 | C:铁制箭矢,钢制箭矢,秘银箭矢,精金箭矢… R:枫木弓,符文标枪,弓匠臂甲 |
| `MelvorBase:Runecrafter` | 符文匠 | NPC | MageTower | 47 | 35 | 3.0 | 1 | 357/117 | 12-103 | C:大地符文,心灵符文,火焰符文,混沌符文… R:大气符文,流水符文,大地符文,火焰符文… |
| `MelvorBase:LowerFloors` | 下层 | Heist | IvoryAthenaeum | 50 | 4000 | 3.0 | 30 | 1420/177 | 11-85 | C:面包,小贼,精金头盔,泥土巫师帽… Fin:底层地图,深渊宝库钥匙模具 |
| `MelvorBase:Archivist` | 典藏官 | NPC | IvoryAthenaeum | 50 | 48 | 3.0 | 1 | 550/140 | 11-85 | C:大气符文,心灵符文,无动力球体,死亡符文… R:象牙藏书院钥匙 |
| `MelvorBase:BanditWoodcutter` | 强盗木匠 | NPC | BanditEncampment | 50 | 41 | 3.0 | 1 | 454/147 | 12-115 | C:木棒,普通原木,橡木,柳木… R:鸟巢,鹰巢,紫衫木,木匠手套… |
| `MelvorBase:AbyssalVaultDoor` | 深渊宝库大门 | Chest | IvoryAthenaeum | 50 | 137 | 8.0 | 1 | 1100/189 | 11-85 | C:枫木,精金锭,火焰符文,衰败符文… |
| `MelvorBase:ForbiddenLibrary` | 禁书库 | Heist | MageTower | 50 | 1213 | 4.0 | 10 | 1420/177 | 29-173 | C:躯体符文,死亡符文,衰败符文,火焰战斗法杖… Fin:火焰战斗魔杖,大地战斗法杖,大气奥秘魔杖,流水奥秘法杖… |
| `MelvorBase:Wizard` | 巫师 | NPC | MageTower | 53 | 42 | 3.0 | 1 | 458/156 | 13-129 | C:混沌符文,躯体符文,死亡符文,大气战斗魔杖… R:沙尘巫师长袍,衰败符文,神秘魔杖 |
| `MelvorBase:Blacksmith` | 铁匠 | NPC | CapitalMarketplace | 53 | 42 | 3.0 | 1 | 458/156 | 13-129 | C:铜制头盔,铜制匕首,铁制剑,铁制头盔… R:精金双手剑,精金头盔,铁匠钳 |
| `MelvorBase:CraftingStall` | 制造用品摊 | Stall | CapitalMarketplace | 55 | 39 | 6.0 | 1 | 339/111 | 0-0 | C:皮革,羊毛,丝线,线… |
| `MelvorBase:BanditLeader` | 强盗首领 | NPC | BanditEncampment | 57 | 47 | 3.0 | 1 | 465/165 | 14-146 | C:钢制箭矢,秘银箭矢,精金箭矢,符文箭矢… R:硬质马鹿皮革靴,铆钉马鹿皮革护腕,强盗弓 |
| `MelvorBase:StolenGoods` | 赃物 | Heist | BanditEncampment | 60 | 2515 | 4.0 | 15 | 1870/207 | 34-242 | C:黄宝石弩箭,小贼,蓝宝石弩箭,红宝石弩箭… Fin:硬质马鹿皮革护腕,硬质马鹿皮革靴,硬质马鹿皮革兜帽,硬质马鹿皮革盾牌… |
| `MelvorBase:Miner` | 矿工 | NPC | KeltestaMiningTown | 61 | 54 | 3.0 | 1 | 594/174 | 15-166 | C:石头,铜矿石,铁矿石,煤炭… R:符文矿石,黎明钢矿石,矿工头盔,矿工靴 |
| `MelvorBase:LockedBankChest` | 上锁的仓库宝箱 | Chest | CapitalMarketplace | 63 | 187 | 8.0 | 1 | 1247/198 | 15-177 | C:黄宝石,蓝宝石,银锭,金锭 R:钻石,珠宝项链,仓库盒,半把仓库宝箱钥匙（b） |
| `MelvorBase:CapitalCitizen` | 都城公民 | NPC | CapitalMarketplace | 65 | 61 | 3.0 | 1 | 600/183 | 15-187 | C:银锭,黄宝石银戒指,黄宝石银护符,蓝宝石银戒指… R:绿宝石银戒指,钻石银戒指,平民鞋,半把仓库宝箱钥匙（a） |
| `MelvorBase:StoneMason` | 石匠 | NPC | KeltestaMiningTown | 66 | 62 | 3.0 | 1 | 602/186 | 16-193 | C:石头,陶土,黑石,黑石粉末… R:未加工的绿宝石,晶洞石,石头,珍稀石头（收藏品） |
| `MelvorBase:DeepMine` | 深层矿井 | Heist | KeltestaMiningTown | 70 | 2364 | 4.0 | 15 | 2420/237 | 38-323 | C:银矿石,符文精华,纯净精华,煤炭… Fin:未加工的钻石,未加工的翡翠,钻石,翡翠… |
| `MelvorBase:CapitalSeedStall` | 都城种子摊 | Stall | CapitalMarketplace | 70 | 57 | 6.0 | 1 | 583/132 | 0-0 | C:玉米种子,西瓜种子,活血草种子,番茄种子… R:桃树种子,橘树种子,芒果树种子 |
| `MelvorBase:Carpenter` | 木匠 | NPC | KeltestaMiningTown | 72 | 47 | 3.0 | 1 | 765/201 | 17-227 | C:普通原木,柚木,桃花心木,魔法木… R:硬橡木,红杉木,祝福原木,凯尔泰斯塔上衣… |
| `MelvorBase:PalaceCitizen` | 王宫居民 | NPC | DesertPalace | 80 | 53 | 3.0 | 1 | 946/255 | 18-278 | C:金锭,黄宝石金戒指,黄宝石金护符,红宝石金戒指… R:钻石金戒指,钻石金护符,时髦上衣 |
| `MelvorBase:OreStall` | 矿石摊 | Stall | KeltestaMiningTown | 85 | 71 | 6.0 | 1 | 739/182 | 0-0 | C:铜矿石,铁矿石,煤炭,银矿石… |
| `MelvorBase:PalaceGuard` | 王宫守卫 | NPC | DesertPalace | 89 | 83 | 3.0 | 1 | 960/283 | 20-341 | C:糖,小贼,精金弯刀,精金手套… R:龙岩手套,龙岩弯刀,王宫弯刀 |
| `MelvorBase:LockedBeastChest` | 上锁的野兽宝箱 | Chest | GolCamp | 90 | 379 | 8.0 | 1 | 2370/315 | 20-349 | C:条纹鬣狗皮,狼毛,疤颚兽角,血鹰利爪… R:驯鹿皮,驯鹿角,兽御师小刀,托拉格栖息地地图… |
| `MelvorBase:GemStall` | 宝石摊 | Stall | DesertPalace | 92 | 76 | 6.0 | 1 | 873/192 | 0-0 | C:未加工的黄宝石,未加工的蓝宝石,未加工的红宝石,未加工的绿宝石… |
| `MelvorBase:PalaceVault` | 王宫宝库 | Heist | DesertPalace | 92 | 5152 | 4.0 | 25 | 3580/353 | 49-546 | C:绿宝石,钻石,绿宝石金戒指,绿宝石金护符… Fin:翡翠金护符,飞翼靴,阿菲罗斯饰章 |
| `MelvorBase:PalaceBattlemage` | 王宫战斗法师 | NPC | DesertPalace | 92 | 112 | 3.0 | 1 | 1118/290 | 21-364 | C:大地符文,大气符文,流水符文,衰败符文… R:元素巫师帽,大地狂怒魔杖,王宫魔杖 |
| `MelvorBase:Hunter` | 猎人 | NPC | GolCamp | 94 | 87 | 3.0 | 1 | 1122/297 | 21-379 | C:基础圈套陷阱,小贼,基础小型捕鸟用具,基础网… R:强化的线,再追踪套组,半把野兽宝箱钥匙（a） |
| `MelvorBase:Chieftain` | 酋长 | NPC | GolCamp | 97 | 94 | 3.0 | 1 | 1126/304 | 22-403 | C:漆黑獠牙箭矢,漆黑獠牙弩箭,龙骨箭矢,龙骨弩箭… R:幽灵护符,猎兽者头盔IV,猎兽者手套 |

## 干扰装置（Thieving Distractions）

| ID | 名称 | 加成 | 需求 |
|---|---|---|---|
| `MelvorBase:PebbleSling` | 卵石投石索 | Thieving.PercentStunInterval -5.0% | Shop:卵石投石索 |
| `MelvorBase:Mischief` | 恶作剧 | Thieving.StunAvoidanceChance +5.0% | 灵巧 Lv.10 |
| `MelvorBase:GoldRingsonaString` | 绳上的金戒指 | Thieving.PercentPerception -5.0% | Shop:绳上的金戒指 |
| `MelvorBase:BaitScattering` | 撒饵引鸟 | Thieving.PercentStunInterval -5.0% | Shop:撒饵引鸟 |
| `MelvorBase:TangledNetting` | 缠结的渔网 | Thieving.StunAvoidanceChance +5.0% | 攻击 Lv.15 |
| `MelvorBase:RareCatch` | 稀有鱼获 | Thieving.PercentPerception -5.0% | BankItemFound: 1× 生锈的古代匕首 |
| `MelvorBase:RottenFishPanic` | 臭鱼惊魂 | Thieving.PercentInterval -5.0% | Shop:臭鱼惊魂 |
| `MelvorBase:BeeFree` | 放蜂出笼 | Thieving.PercentStunInterval -5.0% | Shop:放蜂出笼 |
| `MelvorBase:StinkyFertilizer` | 恶臭肥料 | Thieving.StunAvoidanceChance +5.0% | Shop:恶臭肥料 |
| `MelvorBase:BringTheExpert` | 请来行家 | Thieving.PercentPerception -5.0% | 生火 Lv.25 |
| `MelvorBase:PeculiarTool` | 古怪工具 | Thieving.PercentInterval -5.0% | BankItemFound: 1× 农夫镰刀 |
| `MelvorBase:FlyingBooks` | 飞舞的书本 | Thieving.PercentStunInterval -5.0% | Shop:飞舞的书本 |
| `MelvorBase:UnstableElements` | 不稳定元素 | Thieving.StunAvoidanceChance +5.0% | Shop:不稳定元素 |
| `MelvorBase:FakeWizard` | 冒牌巫师 | Thieving.PercentPerception -5.0% | 魔法 Lv.40 |
| `MelvorBase:HolyDistraction` | 神圣干扰 | Thieving.PercentInterval -5.0% | FiremakingItemSpent: 50× 祝福原木 |
| `MelvorBase:SmallFire` | 小火灾 | Thieving.PercentStunInterval -5.0% | 生火 Lv.55 |
| `MelvorBase:FakeArrows` | 假箭 | Thieving.StunAvoidanceChance +5.0% | Shop:假箭 |
| `MelvorBase:TaintedWine` | 蒙汗药酒 | Thieving.PercentPerception -5.0% | Shop:蒙汗药酒 |
| `MelvorBase:DistractingArchery` | 射箭引开注意 | Thieving.PercentInterval -5.0% | 远程 Lv.50 |
| `MelvorBase:RuneMarbles` | 符文弹珠 | Thieving.PercentStunInterval -5.0% | Shop:符文弹珠 |
| `MelvorBase:SleightofHand` | 障眼法 | Thieving.StunAvoidanceChance +5.0% | 灵巧 Lv.65 |
| `MelvorBase:RareFind` | 稀罕宝贝 | Thieving.PercentPerception -5.0% | Shop:稀罕宝贝 |
| `MelvorBase:Blockade` | 封锁 | Thieving.PercentInterval -5.0% | 防御 Lv.65 |
| `MelvorBase:BakedGoods` | 烘焙点心 | Thieving.PercentStunInterval -5.0% | Shop:烘焙点心 |
| `MelvorBase:BlockedPassage` | 堵塞通道 | Thieving.StunAvoidanceChance +5.0% | 力量 Lv.65 |
| `MelvorBase:RarePickaxe` | 稀有镐 | Thieving.PercentInterval -5.0% | BankItemFound: 1× 石匠镐头（已损坏） |
| `MelvorBase:Sandstorm` | 沙尘暴 | Thieving.PercentPerception -5.0% | ToolbeltItemEquipped({'Item': 'SandstormRing', 'Quantity': 1}) |
| `MelvorBase:OrnamentalDragonSpear` | 装饰龙矛 | Thieving.StunAvoidanceChance +5.0% | Shop:装饰龙矛 |
| `MelvorBase:SlimeGetaway` | 史莱姆脱身术 | Thieving.PercentInterval -5.0% | Shop:史莱姆脱身术 |
| `MelvorBase:CoalMiner` | 煤炭矿工 | Thieving.PercentPerception -5.0% | MiningItemGained: 20,000× 煤炭 |
| `MelvorBase:SandPitfall` | 沙坑陷阱 | Thieving.PercentStunInterval -5.0% | 狩猎 Lv.75 |
| `MelvorBase:RappelGetaway` | 绳降脱身 | Thieving.StunAvoidanceChance +5.0% | 灵巧 Lv.82, 灵巧技巧 绳降 Lv.25 |
| `MelvorBase:DesertMerchant` | 沙漠商人 | Thieving.PercentInterval -5.0% | Shop:沙漠商人 |
| `MelvorBase:BruteForce` | 残暴之力 | Thieving.PercentStunInterval -5.0% | 力量 Lv.80 |
| `MelvorBase:VeteranHunter` | 老手猎人 | Thieving.PercentPerception -5.0% | HuntingAnimalStatistic({'Value': 25, 'Statistic': 'HuntingAnimalTrapped', 'Animal': 'GarTorag'}) |
| `MelvorBase:JungleMedicine` | 丛林药方 | Thieving.PercentInterval -5.0% | Shop:丛林药方 |
