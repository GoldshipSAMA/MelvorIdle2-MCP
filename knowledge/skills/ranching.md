# 畜牧（Ranching，被动技能）

> 实体 ID：`MelvorBase:Ranching` | 动物：20 | 牧地：15 | 围栏：53 | 围栏升级：4 | 变体：165
> 操控提示：购买牧地 `ranching_buy_land` → 建造/升级围栏 `ranching_buy_enclosure` / `ranching_upgrade_enclosure` → 购买围栏升级 `ranching_buy_enclosure_upgrade` → 购入动物 `ranching_buy_animal` → 日常照料 `ranching_maintain`。

## 畜牧动物（Animals）

| ID | 名称 | 等级 | 经验 | 购入费用 | 饲料 | 产出周期(min) | 产物 |
|---|---|---|---|---|---|---|---|
| `MelvorBase:Sheep` | 绵羊 | 1 | 34 | 13,000 金币 |  | 60.0 | 4× 羊毛, 2× 生肉, 2× 化肥 |
| `MelvorBase:Chicken` | 鸡肉 | 5 | 31 | 6,000 金币 | 10× 谷物 | 60.0 | 2× 鸡蛋, 4× 羽毛, 生鸡肉, 化肥 |
| `MelvorBase:Cow` | 奶牛 | 15 | 37 | 24,000 金币 |  | 60.0 | 3× 牛奶, 2× 牛皮, 2× 生牛肉, 3× 化肥 |
| `MelvorBase:Bee` | 蜜蜂 | 25 | 6 | 2,000 金币 | 2× 琥珀藤叶 | 60.0 | 蜂蜜, 2× 蜂蜡 |
| `MelvorBase:Pig` | 猪 | 35 | 40 | 3,000 金币 | 30× 谷物 | 60.0 | 6× 生肉, 2× 化肥 |
| `MelvorBase:Silkworm` | 蚕 | 45 | 8 | 1,000 金币 | 2× 琥珀藤叶 | 60.0 | 3× 丝线 |
| `MelvorBase:Elk` | 马鹿 | 55 | 52 | 100,000 金币 |  | 60.0 | 马鹿皮, 马鹿角, 2× 生肉, 3× 化肥 |
| `MelvorBase:Mealworm` | 面包虫 | 60 | 8 | 1,000 金币 | 2× 刺苔叶 | 60.0 | 2× 面包虫 |
| `MelvorBase:Wolf` | 狼 | 70 | 68 | 63,000 金币 | 4× 生肉 | 60.0 | 2× 狼牙, 狼毛 |
| `MelvorBase:GreenDragon` | 绿龙 | 75 | 116 | 255,000 金币 | 10× 生肉 | 60.0 | 4× 绿龙皮, 2× 小型绿龙鳞 |
| `MelvorBase:BlueDragon` | 蓝龙 | 78 | 120 | 420,000 金币 | 10× 生肉 | 60.0 | 4× 蓝龙皮, 2× 小型蓝龙鳞 |
| `MelvorBase:Caribou` | 驯鹿 | 80 | 76 | 460,000 金币 |  | 60.0 | 驯鹿皮, 2× 驯鹿角, 3× 生肉, 4× 化肥 |
| `MelvorBase:RedDragon` | 红龙 | 82 | 124 | 590,000 金币 | 10× 生肉 | 60.0 | 4× 红龙皮, 2× 小型红龙鳞 |
| `MelvorBase:BlackDragon` | 黑龙 | 86 | 127 | 1,470,000 金币 | 10× 生肉 | 60.0 | 4× 黑龙皮, 2× 小型黑龙鳞 |
| `MelvorBase:TopazGolem` | 黄宝石魔像 | 92 | 138 | 1,000,000 金币 | 晶洞石粉末 | 60.0 | 2× 未加工的黄宝石, 4× 宝石碎片 |
| `MelvorBase:SapphireGolem` | 蓝宝石魔像 | 93 | 146 | 1,100,000 金币 | 晶洞石粉末 | 60.0 | 2× 未加工的蓝宝石, 4× 宝石碎片 |
| `MelvorBase:RubyGolem` | 红宝石魔像 | 94 | 154 | 1,135,000 金币 | 晶洞石粉末 | 60.0 | 2× 未加工的红宝石, 4× 宝石碎片 |
| `MelvorBase:EmeraldGolem` | 绿宝石魔像 | 95 | 162 | 1,225,000 金币 | 晶洞石粉末 | 60.0 | 2× 未加工的绿宝石, 4× 宝石碎片 |
| `MelvorBase:DiamondGolem` | 钻石魔像 | 96 | 170 | 1,850,000 金币 | 晶洞石粉末 | 60.0 | 2× 未加工的钻石, 4× 宝石碎片 |
| `MelvorBase:JadestoneGolem` | 翡翠魔像 | 98 | 178 | 2,160,000 金币 | 晶洞石粉末 | 60.0 | 2× 未加工的翡翠, 4× 宝石碎片 |

## 牧地（Ranching Lands）

| ID | 名称 | 解锁费用 | 需求 |
|---|---|---|---|
| `MelvorBase:Land1` | 地块1 | 5,000 金币 | 畜牧 Lv.1 |
| `MelvorBase:Land2` | 地块2 | 35,000 金币 | 畜牧 Lv.5 |
| `MelvorBase:Land3` | 地块3 | 125,000 金币 | 畜牧 Lv.10 |
| `MelvorBase:Land4` | 地块4 | 250,000 金币 | 畜牧 Lv.15 |
| `MelvorBase:Land5` | 地块5 | 400,000 金币 | 畜牧 Lv.20 |
| `MelvorBase:Land6` | 地块6 | 1,000,000 金币 | 畜牧 Lv.30 |
| `MelvorBase:Land7` | 地块7 | 1,500,000 金币 | 畜牧 Lv.40 |
| `MelvorBase:Land8` | 地块8 | 2,500,000 金币 | 畜牧 Lv.50 |
| `MelvorBase:Land9` | 地块9 | 4,500,000 金币 | 畜牧 Lv.60 |
| `MelvorBase:Land10` | 地块10 | 8,500,000 金币 | 畜牧 Lv.70 |
| `MelvorBase:Land11` | 地块11 | 12,000,000 金币 | 畜牧 Lv.75 |
| `MelvorBase:Land12` | 地块12 | 18,000,000 金币 | 畜牧 Lv.80 |
| `MelvorBase:Land13` | 地块13 | 25,000,000 金币 | 畜牧 Lv.85 |
| `MelvorBase:Land14` | 地块14 | 35,000,000 金币 | 畜牧 Lv.90 |
| `MelvorBase:Land15` | 地块15 | 45,000,000 金币 | 畜牧 Lv.95 |

## 围栏（Enclosures）

| ID | 名称 | 容量 | 适配动物 | 建造费用 | 需求 |
|---|---|---|---|---|---|
| `MelvorBase:ChickenCoopI` | 鸡舍I | 2 | Chicken | 250× 普通原木 | 畜牧 Lv.5, Shop:谷物磨坊 |
| `MelvorBase:ChickenCoopII` | 鸡舍II | 3 | Chicken | 350× 普通原木 | 畜牧 Lv.8, Shop:谷物磨坊 |
| `MelvorBase:ChickenCoopIII` | 鸡舍III | 4 | Chicken | 500× 橡木 | 畜牧 Lv.15, Shop:谷物磨坊 |
| `MelvorBase:ChickenCoopIV` | 鸡舍IV | 6 | Chicken | 500× 柳木 | 畜牧 Lv.25, Shop:谷物磨坊 |
| `MelvorBase:ChickenCoopV` | 鸡舍V | 8 | Chicken | 500× 柚木 | 畜牧 Lv.35, Shop:谷物磨坊 |
| `MelvorBase:ChickenCoopVI` | 鸡舍VI | 10 | Chicken | 625× 枫木, 40× 精金锭 | 畜牧 Lv.45, Shop:谷物磨坊 |
| `MelvorBase:ChickenCoopVII` | 鸡舍VII | 12 | Chicken | 1250× 桃花心木, 75× 符文锭 | 畜牧 Lv.55, Shop:谷物磨坊 |
| `MelvorBase:ChickenCoopVIII` | 鸡舍VIII | 15 | Chicken | 1250× 紫衫木, 100× 黎明钢锭 | 畜牧 Lv.65, Shop:谷物磨坊 |
| `MelvorBase:ChickenCoopIX` | 鸡舍IX | 18 | Chicken | 1500× 魔法木, 150× 黎明钢锭 | 畜牧 Lv.75, Shop:谷物磨坊 |
| `MelvorBase:ChickenCoopX` | 鸡舍X | 20 | Chicken | 2000× 硬橡木, 200× 龙岩锭 | 畜牧 Lv.85, Shop:谷物磨坊 |
| `MelvorBase:ChickenCoopXI` | 鸡舍XI | 22 | Chicken | 2500× 红杉木, 250× 龙岩锭 | 畜牧 Lv.92, Shop:谷物磨坊 |
| `MelvorBase:CowSheepEnclosureI` | 牛羊牧场I | 2 | Sheep, Cow | 200× 普通原木 | 畜牧 Lv.1 |
| `MelvorBase:CowSheepEnclosureII` | 牛羊牧场II | 3 | Sheep, Cow | 300× 普通原木 | 畜牧 Lv.2 |
| `MelvorBase:CowSheepEnclosureIII` | 牛羊牧场III | 4 | Sheep, Cow | 750× 橡木 | 畜牧 Lv.10 |
| `MelvorBase:CowSheepEnclosureIV` | 牛羊牧场IV | 5 | Sheep, Cow | 750× 柳木 | 畜牧 Lv.25 |
| `MelvorBase:CowSheepEnclosureV` | 牛羊牧场V | 6 | Sheep, Cow | 750× 柚木 | 畜牧 Lv.35 |
| `MelvorBase:CowSheepEnclosureVI` | 牛羊牧场VI | 8 | Sheep, Cow | 750× 枫木, 100× 精金锭 | 畜牧 Lv.45 |
| `MelvorBase:CowSheepEnclosureVII` | 牛羊牧场VII | 10 | Sheep, Cow | 1250× 桃花心木, 125× 符文锭 | 畜牧 Lv.55 |
| `MelvorBase:CowSheepEnclosureVIII` | 牛羊牧场VIII | 12 | Sheep, Cow | 1500× 紫衫木, 200× 黎明钢锭 | 畜牧 Lv.65 |
| `MelvorBase:CowSheepEnclosureIX` | 牛羊牧场IX | 14 | Sheep, Cow | 2000× 魔法木, 350× 黎明钢锭 | 畜牧 Lv.75 |
| `MelvorBase:CowSheepEnclosureX` | 牛羊牧场X | 16 | Sheep, Cow | 2500× 硬橡木, 450× 龙岩锭 | 畜牧 Lv.85 |
| `MelvorBase:CowSheepEnclosureXI` | 牛羊牧场XI | 18 | Sheep, Cow | 3000× 红杉木, 625× 龙岩锭 | 畜牧 Lv.94 |
| `MelvorBase:PigEnclosureI` | 猪圈I | 3 | Pig | 750× 柳木 | 畜牧 Lv.35, Shop:谷物磨坊 |
| `MelvorBase:PigEnclosureII` | 猪圈II | 6 | Pig | 750× 柚木 | 畜牧 Lv.40, Shop:谷物磨坊 |
| `MelvorBase:PigEnclosureIII` | 猪圈III | 10 | Pig | 750× 枫木, 175× 精金锭 | 畜牧 Lv.50, Shop:谷物磨坊 |
| `MelvorBase:PigEnclosureIV` | 猪圈IV | 12 | Pig | 1250× 紫衫木, 350× 符文锭 | 畜牧 Lv.65, Shop:谷物磨坊 |
| `MelvorBase:PigEnclosureV` | 猪圈V | 15 | Pig | 2000× 魔法木, 625× 黎明钢锭 | 畜牧 Lv.80, Shop:谷物磨坊 |
| `MelvorBase:PigEnclosureVI` | 猪圈VI | 18 | Pig | 3000× 红杉木, 1000× 黎明钢锭 | 畜牧 Lv.93, Shop:谷物磨坊 |
| `MelvorBase:BeeEnclosureI` | 蜂箱I | 10 | Bee | 500× 柳木 | 畜牧 Lv.25 |
| `MelvorBase:BeeEnclosureII` | 蜂箱II | 30 | Bee | 1250× 桃花心木 | 畜牧 Lv.50 |
| `MelvorBase:BeeEnclosureIII` | 蜂箱III | 50 | Bee | 2000× 魔法木 | 畜牧 Lv.75 |
| `MelvorBase:BeeEnclosureIV` | 蜂箱IV | 70 | Bee | 3000× 红杉木 | 畜牧 Lv.95 |
| `MelvorBase:WormEnclosureI` | 养虫柜I | 5 | Silkworm, Mealworm | 750× 枫木 | 畜牧 Lv.45 |
| `MelvorBase:WormEnclosureII` | 养虫柜II | 15 | Silkworm, Mealworm | 1500× 紫衫木 | 畜牧 Lv.66 |
| `MelvorBase:WormEnclosureIII` | 养虫柜III | 22 | Silkworm, Mealworm | 2250× 魔法木 | 畜牧 Lv.75 |
| `MelvorBase:WormEnclosureIV` | 养虫柜IV | 30 | Silkworm, Mealworm | 3000× 红杉木 | 畜牧 Lv.96 |
| `MelvorBase:ElkEnclosureI` | 马鹿围栏I | 2 | Elk, Caribou | 1500× 桃花心木, 150× 精金锭 | 畜牧 Lv.55, 狩猎捕获物种 温顺麋鹿 ≥ 1 |
| `MelvorBase:ElkEnclosureII` | 马鹿围栏II | 4 | Elk, Caribou | 2250× 紫衫木, 175× 符文锭 | 畜牧 Lv.65, 狩猎捕获物种 温顺麋鹿 ≥ 1 |
| `MelvorBase:ElkEnclosureIII` | 马鹿围栏III | 6 | Elk, Caribou | 3000× 魔法木, 300× 黎明钢锭 | 畜牧 Lv.75, 狩猎捕获物种 温顺麋鹿 ≥ 1 |
| `MelvorBase:ElkEnclosureIV` | 马鹿围栏IV | 8 | Elk, Caribou | 3500× 硬橡木, 300× 龙岩锭 | 畜牧 Lv.85, 狩猎捕获物种 温顺麋鹿 ≥ 1 |
| `MelvorBase:ElkEnclosureV` | 马鹿围栏V | 12 | Elk, Caribou | 4000× 红杉木, 500× 龙岩锭 | 畜牧 Lv.95, 狩猎捕获物种 温顺麋鹿 ≥ 1 |
| `MelvorBase:WolfEnclosureI` | 狼穴I | 3 | Wolf | 500× 紫衫木, 200× 符文锭 | 畜牧 Lv.70, 击杀 1× 狼 |
| `MelvorBase:WolfEnclosureII` | 狼穴II | 5 | Wolf | 1000× 魔法木, 350× 黎明钢锭 | 畜牧 Lv.77, 击杀 1× 狼 |
| `MelvorBase:WolfEnclosureIII` | 狼穴III | 8 | Wolf | 1500× 硬橡木, 500× 龙岩锭 | 畜牧 Lv.85, 击杀 1× 狼 |
| `MelvorBase:WolfEnclosureIV` | 狼穴IV | 12 | Wolf | 2000× 红杉木, 750× 龙岩锭 | 畜牧 Lv.97, 击杀 1× 狼 |
| `MelvorBase:DragonEnclosureI` | 龙巢I | 2 | GreenDragon, BlueDragon, RedDragon, BlackDragon | 150× 石头, 500× 符文锭, 250× 红宝石 | 畜牧 Lv.75, 击杀 1× 绿龙 |
| `MelvorBase:DragonEnclosureII` | 龙巢II | 3 | GreenDragon, BlueDragon, RedDragon, BlackDragon | 300× 石头, 750× 黎明钢锭, 300× 绿宝石 | 畜牧 Lv.82 |
| `MelvorBase:DragonEnclosureIII` | 龙巢III | 4 | GreenDragon, BlueDragon, RedDragon, BlackDragon | 500× 石头, 800× 龙岩锭, 750× 钻石 | 畜牧 Lv.88, 击杀 1× 绿龙 |
| `MelvorBase:DragonEnclosureIV` | 龙巢IV | 5 | GreenDragon, BlueDragon, RedDragon, BlackDragon | 1000× 石头, 1250× 龙岩锭, 1250× 翡翠 | 畜牧 Lv.96, 击杀 1× 绿龙 |
| `MelvorBase:GolemEnclosureI` | 魔像采石场I | 2 | TopazGolem, SapphireGolem, RubyGolem, EmeraldGolem, DiamondGolem, JadestoneGolem | 500× 石头, 500× 硬橡木, 2000× 纯净精华 | 畜牧 Lv.92, 采矿 Lv.99 |
| `MelvorBase:GolemEnclosureII` | 魔像采石场II | 3 | TopazGolem, SapphireGolem, RubyGolem, EmeraldGolem, DiamondGolem, JadestoneGolem | 1000× 石头, 1000× 红杉木, 3000× 纯净精华 | 畜牧 Lv.94, 采矿 Lv.99 |
| `MelvorBase:GolemEnclosureIII` | 魔像采石场III | 4 | TopazGolem, SapphireGolem, RubyGolem, EmeraldGolem, DiamondGolem, JadestoneGolem | 1500× 石头, 1500× 红杉木, 5000× 纯净精华 | 畜牧 Lv.96, 采矿 Lv.99 |
| `MelvorBase:GolemEnclosureIV` | 魔像采石场IV | 6 | TopazGolem, SapphireGolem, RubyGolem, EmeraldGolem, DiamondGolem, JadestoneGolem | 3000× 石头, 2500× 红杉木, 8000× 纯净精华 | 畜牧 Lv.98, 采矿 Lv.99 |

## 围栏升级（Enclosure Upgrades）

| ID | 名称 | 费用 | 加成 |
|---|---|---|---|
| `MelvorBase:AshenEnclosureSupport` | 灰烬围栏支架 | 500× 灰烬原木 | Ranching.EnclosureMaintenanceSkipChance +25.0% |
| `MelvorBase:IronsteelEnclosureSupport` | 钢铁围栏支架 | 300× 钢铁锭 | Ranching.EnclosureMaintenanceSkipChance +5.0% |
| `MelvorBase:DragonruneEnclosureSupport` | 龙符文围栏支架 | 800× 龙符文锭 | Ranching.EnclosureMaintenanceSkipChance +5.0%, Ranching.FlatHappiness +0.01 |
| `MelvorBase:NightreedBedding` | 夜芦垫料 | 600× 夜芦编织物, 100× 丝线, 1000× 羽毛 | PercentXPGained +1.0%, Ranching.FlatHappiness +0.01 |
