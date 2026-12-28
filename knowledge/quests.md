# Melvor Idle 2 任务系统（Quests）全览

> 离线提取自 `MelvorBase.json`，共 **37** 个任务（含 Act 1 / Act 2 主线、后续主线占位、支线任务）。
> 主线任务按 Act 1 (`MQ1`→`MQ8`) → Act 2 (`MQ9`→`MQ17`) 串行推进；支线任务 (`SideQuests`) 多无前置任务，可与技能练级并行推进。
> **计划调度避坑**：任务制作/破墙步（如 `CanyonSupport` 10 步、`FortressWall1/2` 50 HP、`ReinforcedWoodcuttersAxe` 25 步）**严禁用 `action_count` 判停**；请用 `{"quest_step_done": {"quest": "MelvorBase:MQ5", "step": "2"}}`（**`step` 必须为字符串**）、`item_gained` 或 `item_qty`（注意任务制造目标只计活跃期新增量）。

## 第一幕（8 个）

### `MelvorBase:MQ1` — 准备尖锐的武器
- **提示/推荐要求**：Must be able to defeat a Combat Level 1 Enemy using Ranged Combat Style
- **奖励**：2,000 金币, 150× 石制箭矢, 50× 虾
  - **Step 0** (`0`): 提交材料/费用: 24× 石制箭矢 *(说明: Just putting some pointy rocks on some wood, nothing too tough.)*
  - **Step 1** (`1`): 击杀 3× 射箭靶 [远程] *(说明: If I didn't know better, I'd say they were aiming at me.)*

### `MelvorBase:MQ2` — 钓鱼钓出大麻烦
- **前置条件**：Quest:准备尖锐的武器(MQ1)
- **提示/推荐要求**：Must be able to defeat a Combat Level 4 Enemy multiple times; 钓鱼 Lv.6; 锻造 Lv.6
- **奖励**：5,000 金币, 100× 铜锭
  - **Step 0** (`0`): 提交材料/费用: 3× 铜制剑 *(说明: Swords are plenty sharp, that'll do.)*
  - **Step 1** (`1`): 通过 钓鱼 获取 15× 生沙丁鱼 *(说明: Just catch some fish and don't look suspicious. Easy.)*
  - **Step 2** (`2`): 击杀 5× 哥布林伏击手 *(说明: I'm not going to let [Companion Name] beat me!)*

### `MelvorBase:MQ3` — 生篝火烤野猪
- **前置条件**：Quest:钓鱼钓出大麻烦(MQ2)
- **提示/推荐要求**：Must be able to defeat a Combat Level 8 Enemy; 伐木 Lv.10; 采矿 Lv.10; 钓鱼 Lv.23; 烹饪 Lv.27
- **奖励**：10,000 金币, 150× 鳟鱼, 15× 鸟巢, 15× 晶洞石, 5× 橡树种子
  - **Step 0** (`0`): 伐木 1× 木料残骸 | 采矿 1× 碎石堆 *(说明: A little cleanup could go a long way to making things feel a bit more put together.)*
  - **Step 1** (`1`): 提交材料/费用: 50× 鲭鱼饵 → 通过 钓鱼 获取 15× 生鳟鱼 *(说明: Nothing too flashy, just gotta pull up enough fish to show them how it's done.)*
  - **Step 2** (`2`): 击杀 1× 暴怒野猪 *(说明: There's no helping it, then!)*

### `MelvorBase:MQ4` — 迷雾里探路
- **前置条件**：Quest:生篝火烤野猪(MQ3)
- **提示/推荐要求**：Must be able to defeat a Combat Level 8 Enemy; 锻造 Lv.12; 制造 Lv.12
- **奖励**：20,000 金币, 250× 皮革, 250× 铁锭, 250× 钢锭
  - **Step 0** (`0`): 锻造 制作 6× 攀爬钩 | 制造 制作 3× 攀爬手套 | 制造 制作 3× 攀爬靴 | 制造 制作 3× 攀爬绳索 | 制造 制作 3× 攀爬系带 | 提交材料/费用: 6× 攀爬钩, 3× 攀爬手套, 3× 攀爬靴, 3× 攀爬绳索, 3× 攀爬系带 *(说明: I should be able to follow Gloob's schematics easy enough.)*

### `MelvorBase:MQ5` — 乱石大混战
- **前置条件**：Quest:迷雾里探路(MQ4)
- **提示/推荐要求**：Must be able to defeat a Combat Level 15 Dungeon Boss multiple times; Must be able to defeat a Combat Level 25 Enemy multiple times; 采矿 Lv.18; 制造 Lv.25; 符文锻造 Lv.20; 锻造 Lv.22
- **奖励**：25,000 金币, 2× 地精锻造手套, 500× 煤炭, 500× 符文精华, 150× 未加工的黄宝石, 150× 未加工的蓝宝石
  - **Step 0** (`0`): 制造 制作 1× 硫磺防护手套 → 提交材料/费用: 25× 不稳定的火焰符文 *(说明: Chisel first, then make them into volatile bombs. Easy.)*
  - **Step 1** (`1`): 击杀 5× 暴躁魔像 *(说明: I don't suppose they're interested in talking this one out.)*
  - **Step 2** (`2`): 提交材料/费用: 10× 钢制岩锚 → 制造 制作 10× 峡谷攀登辅助工具 *(说明: Maybe I should ask someone in the mines..? Nah, what's the worst that could happen?)*

### `MelvorBase:MQ6` — 逃出地牢
- **前置条件**：Quest:乱石大混战(MQ5)
- **提示/推荐要求**：伐木 Lv.25; 锻造 Lv.25; 狩猎 Lv.23
- **奖励**：30,000 金币, 250× 橡木, 200× 柳木
  - **Step 0** (`0`): 提交材料/费用: 10× 银锭 *(说明: Gold coins aren't good enough, eh?)*
  - **Step 1** (`1`): 伐木 1× 要塞城墙 → 锻造 制作 1× 加固木匠斧 → 伐木 1× 受损的要塞城墙 *(说明: Just press it into the wall and cut, no problem.)*

### `MelvorBase:MQ7` — 疯狂砍树
- **前置条件**：Quest:逃出地牢(MQ6)
- **提示/推荐要求**：Must be able to defeat a Combat Level 35 Miniboss; 伐木 Lv.30; 生火 Lv.30; 烹饪 Lv.23; 农务 Lv.21
- **奖励**：35,000 金币, 100× 草莓蛋糕, 20× 鸟巢
  - **Step 0** (`0`): 提交材料/费用: 5× 草莓蛋糕 *(说明: Good food always makes you feel better.)*
  - **Step 1** (`1`): 击杀 1× 腐化树人 *(说明: Time for a little bit of payback.)*
  - **Step 2** (`2`): 通过 伐木 获取 25× 树人残骸 → 生火燃烧 25× 树人残骸 *(说明: Let's make them a bit smaller, turned into ash.)*

### `MelvorBase:MQ8` — 陷入激战
- **前置条件**：Quest:疯狂砍树(MQ7)
- **提示/推荐要求**：Must be able to defeat a Combat Level 36 Enemy multiple times; Must be able to defeat a Combat Level 39 Pinnacle Boss; 伐木 Lv.39; 生火 Lv.39
- **奖励**：80,000 金币, 200× 香蕉煎饼, 2000× 秘银标枪, 3000× 大气符文, 3000× 流水符文, 3000× 大地符文, 3000× 火焰符文, 1500× 混沌符文
  - **Step 0** (`0`): 生火燃烧 1× 火盆1 | 生火燃烧 1× 火盆2 | 生火燃烧 1× 火盆3 *(说明: If I want any supplies, I should take them from the cart before the attack starts in earnest.)*
  - **Step 1** (`1`): 伐木 1× 要塞大门 *(说明: We have to get through this gate!)*
  - **Step 2** (`2`): 击杀 1× 幕后头目 *(说明: We will not fall. Not this time.)*

## 第二幕（9 个）

### `MelvorBase:MQ9` — 风中的沙
- **前置条件**：Quest:陷入激战(MQ8)
- **提示/推荐要求**：锻造 Lv.35; 狩猎 Lv.35; 烹饪 Lv.40
- **奖励**：60,000 金币, 250× 秘银锭, 250× 鸡肉三明治, 3× 柚树种子
  - **Step 0** (`0`): 狩猎捕获 1× 囚犯马车 *(说明: They travelled a long, long way.)*
  - **Step 1** (`1`): 提交材料/费用: 75× 柚木, 25× 钢制剑, 25× 钢制盾牌, 25× 钢制胸甲 *(说明: I should provide some basic supplies to help.)*
  - **Step 2** (`2`): 提交材料/费用: 5× 救济口粮（肉类）, 5× 救济口粮（海鲜）, 5× 救济口粮（素食） *(说明: Wow, they're well stocked. That's helpful, at least.)*

### `MelvorBase:MQ10` — 通往梅尔沃之路
- **前置条件**：Quest:风中的沙(MQ9)
- **提示/推荐要求**：Must be able to defeat a Combat Level 40 Enemy multiple times; Must be able to defeat a Combat Level 42 Enemy multiple times; Must be able to defeat a Combat Level 40 Miniboss; 制造 Lv.45; 伐木 Lv.45; 猎物加工 Lv.20; 狩猎 Lv.45; 生火 Lv.42; 扒窃 Lv.32
- **奖励**：80,000 金币, 2× 精细萃取手套, 250× 秘银提灯（已点燃）, 1000× 小贼, 250× 金锭, 150× 鲑鱼; Unlocks the Silted Oasis Combat Area.
  - **Step 0** (`0`): 击杀 1× 丝背圣甲虫 | 通过 战斗 获取 1× 丝背圣甲虫纤维 | 击杀 1× 淤泥纺丝者 | 通过 战斗 获取 1× 淤泥蛛丝 | 通过 制造 获取 1× 仙人掌过滤器 | 通过 制造 获取 1× 带过滤器的药瓶 → 伐木 1× 扭曲仙人掌 | 通过 伐木 获取 1× 异变仙人掌汁液 *(说明: With enough of these, we should be able to make it to Clearwater!)*
  - **Step 1** (`1`): 击杀 1× 跳舞仙人掌 *(说明: That hurt, but I guess it's fair.)*
  - **Step 2** (`2`): 通过 猎物加工 获取 1× 石跳兽手套 → 狩猎捕获 5× 幼年石跳兽 *(说明: Individually, these aren't too bad.)*
  - **Step 3** (`3`): 生火燃烧 3× 烟熏石跳兽 *(说明: Hopefully this will persuade them to come out and say hello.)*
  - **Step 4** (`4`): 通过 制造 获取 1× 防毒面具 → 击杀 1× 成年石跳兽 *(说明: You'd really better taste good.)*
  - **Step 5** (`5`): 扒窃 1× 都城守卫 | 通过 扒窃 获取 2× 被没收的访客通行证 *(说明: I mean... They won't mind if we borrow them, right?)*

### `MelvorBase:MQ11` — 大城市
- **前置条件**：Quest:通往梅尔沃之路(MQ10)
- **提示/推荐要求**：Must be able to defeat a Combat Level 45 Enemy multiple times; 弓匠 Lv.45; 狩猎 Lv.45; 草药学 Lv.45
- **奖励**：90,000 金币, 250× 精金锭, 250× 枫木; Unlocks the Sea Cliffside Combat Area
  - **Step 0** (`0`): 击杀 10× 海狮鹫 *(说明: Here they come!)*
  - **Step 1** (`1`): 通过 弓匠 获取 100× 海狮鹫箭矢 → 提交材料/费用: 100× 海狮鹫箭矢 *(说明: He'd better win.)*
  - **Step 2** (`2`): 通过 狩猎 获取 4× 瓶中毒蝶 → 通过 草药学 获取 1× 精准射击药水 | 提交材料/费用: 精准射击药水 *(说明: None of this looks too rare, thankfully.)*

### `MelvorBase:MQ12` — 象牙藏书院
- **前置条件**：Quest:大城市(MQ11)
- **提示/推荐要求**：Must be able to defeat a Combat Level 45 Enemy multiple times; Must be able to defeat a Combat Level 50 Dungeon Boss; 符文锻造 Lv.50; 扒窃 Lv.50; 锻造 Lv.50; 灵巧 Lv.45
- **奖励**：110,000 金币; (Coming Soon) Unlocks the Summoning Skill (Coming Soon) Unlocks the Ivory Athenaeum Thieving Location (Summoning themed)
  - **Step 0** (`0`): 通过 符文锻造 获取 1× 象牙藏书院风帽 | 通过 符文锻造 获取 1× 象牙藏书院长袍 | 通过 符文锻造 获取 1× 象牙藏书院下装 → 扒窃 1× 典藏官 | 通过 扒窃 获取 1× 象牙藏书院钥匙 → 扒窃 1× 下层 | 通过 扒窃 获取 1× 底层地图 | 通过 扒窃 获取 1× 深渊宝库钥匙模具 *(说明: This mission might be next to impossible.)*
  - **Step 1** (`1`): 通过 锻造 获取 1× 深渊矿石锭 | 通过 锻造 获取 1× 深渊宝库钥匙 | 扒窃 1× 深渊宝库大门 *(说明: The vision proved particularly useful, didn't it?)*
  - **Step 2** (`2`): 通关 1× 深渊宝库 *(说明: I don't think he's going to let us out of here.)*
  - **Step 3** (`3`): 灵巧完成 1× 逃离深渊宝库 *(说明: We need to escape, NOW!)*

### `MelvorBase:MQ13` — 倒霉的占卜师
- **前置条件**：Quest:象牙藏书院(MQ12)
- **提示/推荐要求**：Must be able to defeat a Combat Level 55 Enemy multiple times; 狩猎 Lv.40; 猎物加工 Lv.45; 草药学 Lv.45; 生火 Lv.55
- **奖励**：120,000 金币, 100× 加固圈套陷阱, 100× 加固小型捕鸟用具
  - **Step 0** (`0`): 狩猎捕获 1× 梦尾兽 | 通过 狩猎 获取 1× 梦叶 | 通过 猎物加工 获取 3× 研磨后的梦境之叶 | 通过 草药学 获取 1× 先知熏香 → 生火燃烧 1× 先知熏香 *(说明: I doubt Talm will let us take his equipment after this. The recipe won't do us any good afterwards.)*
  - **Step 1** (`1`): 击杀 3× 初学炼魂师 | 击杀 3× 幼年炼魂师 *(说明: We can take them.)*

### `MelvorBase:MQ14` — 星光满天
- **前置条件**：Quest:倒霉的占卜师(MQ13)
- **提示/推荐要求**：Must be able to defeat a Combat Level 55 Enemy multiple times; 灵巧技巧 攀爬 Lv.20; 灵巧技巧 跳跃 Lv.20; 灵巧技巧 躲避 Lv.20; 星象学 Lv.55
- **奖励**：130,000 金币, 500× 星尘, 100× 樱桃馅饼
  - **Step 0** (`0`): 条件:灵巧技巧 攀爬 Lv.20 | 条件:灵巧技巧 跳跃 Lv.20 | 条件:灵巧技巧 躲避 Lv.20 *(说明: I need to improve my techniques.)*
  - **Step 1** (`1`): 击杀 6× 初学炼魂师 | 击杀 6× 幼年炼魂师 *(说明: Not these again...)*
  - **Step 2** (`2`): 星象学观测 1× 塞迪尔的指引之路 | 星象学观测 1× 艾丽丹的指引之路 | 星象学观测 1× 希里亚的指引之路 *(说明: What does Era wish for us to see?)*

### `MelvorBase:MQ15` — 寒地探秘
- **前置条件**：Quest:星光满天(MQ14)
- **提示/推荐要求**：Must be able to defeat a Combat Level 60 Miniboss; 制造 Lv.55; 生火 Lv.60; 采矿 Lv.62
- **奖励**：160,000 金币, 350× 紫衫木, 2500× 煤炭, 100× 绿宝石
  - **Step 0** (`0`): 通过 制造 获取 1× 温暖帽 | 通过 制造 获取 1× 温暖背心 | 通过 制造 获取 1× 温暖护腿 | 通过 制造 获取 1× 温暖靴 | 通过 制造 获取 1× 温暖手套 → 生火燃烧 3× 枫木 → 采矿 1× 寒冰之门 → 生火燃烧 3× 桃花心木 → 采矿 1× 寒冰之门 → 生火燃烧 3× 紫衫木 → 采矿 1× 寒冰之门 *(说明: Melting alone won't do it. We'll need to hack away at the ice, too.)*
  - **Step 1** (`1`): 击杀 1× 冰霜雪人 *(说明: Good morning?)*

### `MelvorBase:MQ16` — 修船出海
- **前置条件**：Quest:寒地探秘(MQ15)
- **提示/推荐要求**：农务 Lv.63; 锻造 Lv.65; 制造 Lv.65
- **奖励**：160,000 金币, 25× 鹰巢, 250× 马鹿皮, 250× 符文锭
  - **Step 0** (`0`): 农务种植 1× 玉米 | 农务种植 1× 西瓜 | 农务种植 1× 番茄 *(说明: Head inland enough, should be able to grow something.)*
  - **Step 1** (`1`): 锻造 制作 1× 船龙骨修理工具 *(说明: I'll need to make something that'll help it weather the rocky shore.)*
  - **Step 2** (`2`): 制造 制作 1× 船帆修理工具 *(说明: It can't be that hard, can it?)*

### `MelvorBase:MQ17` — 沉没之塔
- **前置条件**：Quest:修船出海(MQ16)
- **提示/推荐要求**：Must be able to defeat a Combat Level 67 Enemy multiple times; Must be able to defeat a Combat Level 69 Pinnacle Boss; 星象学 希里亚 解锁主节点 ≥ 2; 草药学 Lv.69; 灵巧 Lv.60; 伐木 Lv.69; 钓鱼 Lv.69
- **奖励**：300,000 金币, 2000× 星尘, 500× 黎明钢锭, 400× 千层面, 100× 斯波里尔草种子, 2000× 黎明钢箭矢, 4000× 衰败符文
  - **Step 0** (`0`): 条件:星象学 希里亚 解锁主节点 ≥ 2 *(说明: Astrology (Following stars through rocks))*
  - **Step 1** (`1`): 击杀 10× 近战融合体 | 击杀 10× 远程融合体 | 击杀 10× 魔法融合体 *(说明: I think we're doing them a favor.)*
  - **Step 2** (`2`): 通过 草药学 获取 1× 重生药水 *(说明: This feels... right.)*
  - **Step 3** (`3`): 灵巧完成 1× 血肉通道 → 灵巧完成 1× 筋腱裂谷 *(说明: This is going to be extremely dangerous.)*
  - **Step 4** (`4`): 击杀 1× 塔尔姆 *(说明: What happened to you..?)*

## 主线任务（10 个）

### `MelvorBase:MQ18` — MQ18
- **奖励**：69 金币
  - **Step 0** (`0`): 提交材料/费用: 1 金币 *(说明: What can you tell me? (Divination))*
  - **Step 1** (`1`): 提交材料/费用: 1 金币 *(说明: Bring me back to what you wish to show me. (Divination))*

### `MelvorBase:MQ19` — MQ19
- **奖励**：69 金币
  - **Step 0** (`0`): 提交材料/费用: 1 金币 *(说明: Damn him.)*
  - **Step 1** (`1`): 提交材料/费用: 1 金币 *(说明: The Dreamers... what can they teach me?)*
  - **Step 2** (`2`): 提交材料/费用: 1 金币 *(说明: [Exclusive Content Agility] X/X [Exclusive Content Agility])*
  - **Step 3** (`3`): 提交材料/费用: 1 金币 *(说明: This 'ought to be good!)*

### `MelvorBase:MQ20` — MQ20
- **奖励**：69 金币
  - **Step 0** (`0`): 提交材料/费用: 1 金币 *(说明: I've got first watch, I suppose.)*
  - **Step 1** (`1`): 提交材料/费用: 1 金币 *(说明: It looks like a whole pack has come out to greet us.)*
  - **Step 2** (`2`): 提交材料/费用: 1 金币 *(说明: This is some of the toughest meat I've worked with...)*
  - **Step 3** (`3`): 提交材料/费用: 1 金币 *(说明: It's almost like they don't want people coming up here!)*

### `MelvorBase:MQ21` — MQ21
- **奖励**：69 金币
  - **Step 0** (`0`): 提交材料/费用: 1 金币 *(说明: It it a pull door..?)*
  - **Step 1** (`1`): 提交材料/费用: 1 金币 *(说明: Let's see what this dwarf has got!)*
  - **Step 2** (`2`): 提交材料/费用: 1 金币 *(说明: Don't have much of a choice now, do we?)*
  - **Step 3** (`3`): 提交材料/费用: 1 金币 *(说明: Nothing too scary, then?)*

### `MelvorBase:MQ22` — MQ22
- **奖励**：69 金币
  - **Step 0** (`0`): 提交材料/费用: 1 金币 *(说明: I've been working on the Stoneeeeway~)*
  - **Step 1** (`1`): 提交材料/费用: 1 金币 *(说明: Come on... Someone has to be out of place...)*
  - **Step 2** (`2`): 提交材料/费用: 1 金币 *(说明: Oh no...)*

### `MelvorBase:MQ23` — MQ23
- **奖励**：69 金币
  - **Step 0** (`0`): 提交材料/费用: 1 金币 *(说明: I'll focus on breaking up the bigger rocks.)*
  - **Step 1** (`1`): 提交材料/费用: 1 金币 *(说明: Please don't blow up, please don't blow up, please don't blo-)*
  - **Step 2** (`2`): 提交材料/费用: 1 金币 *(说明: They have to pay.)*

### `MelvorBase:MQ24` — MQ24
- **奖励**：69 金币
  - **Step 0** (`0`): 提交材料/费用: 1 金币 *(说明: Her house simply isn't enough. How about a proper cookhouse? Maybe she'll be able to get some help then, too?)*
  - **Step 1** (`1`): 提交材料/费用: 1 金币 *(说明: Do we just plant these in the ground or..?)*
  - **Step 2** (`2`): 提交材料/费用: 1 金币 *(说明: This feels a little unorthodox.)*
  - **Step 3** (`3`): 提交材料/费用: 1 金币 *(说明: A bit of this, and a bit of that...)*

### `MelvorBase:MQ25` — MQ25
- **奖励**：69 金币
  - **Step 0** (`0`): 提交材料/费用: 1 金币 *(说明: Should come to a point here, maybe a handle made of...)*
  - **Step 1** (`1`): 提交材料/费用: 1 金币 *(说明: I wonder how Flamberian bodies handle stardust...)*
  - **Step 2** (`2`): 提交材料/费用: 1 金币 *(说明: Just... stay still!)*

### `MelvorBase:MQ26` — MQ26
- **奖励**：69 金币
  - **Step 0** (`0`): 提交材料/费用: 1 金币 *(说明: What's going on up here?)*
  - **Step 1** (`1`): 提交材料/费用: 1 金币 *(说明: Who's a good monster?)*
  - **Step 2** (`2`): 提交材料/费用: 1 金币 *(说明: I feel soggy and miserable.)*
  - **Step 3** (`3`): 提交材料/费用: 1 金币 *(说明: They started it.)*
  - **Step 4** (`4`): 提交材料/费用: 1 金币 *(说明: Has to be what we're looking for.)*

### `MelvorBase:MQ27` — MQ27
- **奖励**：69 金币
  - **Step 0** (`0`): 提交材料/费用: 1 金币 *(说明: I can't wait to see them in action.)*
  - **Step 1** (`1`): 提交材料/费用: 1 金币 *(说明: I just have to reel them in before the shadows do.)*
  - **Step 2** (`2`): 提交材料/费用: 1 金币 *(说明: Today, the beast dies.)*

## 支线任务（10 个）

### `MelvorBase:SeedsofSustenance` — 维持生计的种子
- **奖励**：69 金币
  - **Step 0** (`0`): 提交材料/费用: 普通原木 → 提交材料/费用: 橡木 *(说明: Only the best for Lira. I'll need to harvest some fresh produce, then hand it over.)*
  - **Step 1** (`1`): 提交材料/费用: 普通原木 → 提交材料/费用: 橡木 *(说明: It's a large fireplace, it'll take a lot of wood to fill, and a decent bit of effort to get it all burning.)*

### `MelvorBase:PackingLunch` — 准备午餐
- **奖励**：69 金币
  - **Step 0** (`0`): 提交材料/费用: 普通原木 → 提交材料/费用: 橡木 *(说明: What would a man like him even like? Fish, maybe?)*
  - **Step 1** (`1`): 提交材料/费用: 普通原木 → 提交材料/费用: 橡木 *(说明: I need to make sure the bolts are well-made so they'll hold a man of that size, only way to do that is to do it myself.)*

### `MelvorBase:MorallyEthicalGraverobbing` — 合乎伦理的盗墓
- **奖励**：69 金币
  - **Step 0** (`0`): 提交材料/费用: 普通原木 → 提交材料/费用: 橡木 *(说明: Some steel for the heads, and willow logs for the shafts should be plenty strong enough.)*
  - **Step 1** (`1`): 提交材料/费用: 普通原木 → 提交材料/费用: 橡木 *(说明: I have the feeling I'm going to be here a while...)*
  - **Step 2** (`2`): 提交材料/费用: 普通原木 → 提交材料/费用: 橡木 *(说明: Morlin really isn't holding back on asking away, is he?)*

### `MelvorBase:LifesABeach` — 海滩生活
- **奖励**：69 金币
  - **Step 0** (`0`): 提交材料/费用: 普通原木 → 提交材料/费用: 橡木 *(说明: Maybe I'll reel it in, whatever it is.)*
  - **Step 1** (`1`): 提交材料/费用: 普通原木 → 提交材料/费用: 橡木 *(说明: I wonder if I should toss him back..?)*
  - **Step 2** (`2`): 提交材料/费用: 普通原木 → 提交材料/费用: 橡木 *(说明: How do people even use these things?)*

### `MelvorBase:MageintheMaking` — 法师觉醒
- **奖励**：69 金币
  - **Step 0** (`0`): 提交材料/费用: 普通原木 → 提交材料/费用: 橡木 *(说明: I'm sure nothing could possibly go wrong arming her.)*
  - **Step 1** (`1`): 提交材料/费用: 普通原木 → 提交材料/费用: 橡木 *(说明: I never fancied myself a teacher, but let's take a stab at it.)*
  - **Step 2** (`2`): 提交材料/费用: 普通原木 → 提交材料/费用: 橡木 *(说明: Maybe she'll be a bit better now?)*
  - **Step 3** (`3`): 提交材料/费用: 普通原木 → 提交材料/费用: 橡木 *(说明: Surely... Surely, teaching her to arm herself can't go wrong.)*

### `MelvorBase:HarvestFestival` — 丰收节
- **奖励**：69 金币
  - **Step 0** (`0`): 提交材料/费用: 普通原木 → 提交材料/费用: 橡木 *(说明: I'm not too sure how much they'll need... let's get quite a bit.)*
  - **Step 1** (`1`): 提交材料/费用: 普通原木 → 提交材料/费用: 橡木 *(说明: I'm going to need you to grow... a bit faster.)*
  - **Step 2** (`2`): 提交材料/费用: 普通原木 → 提交材料/费用: 橡木 *(说明: Take one, cook it, pass it on. Take on, cook it, pass it on...)*
  - **Step 3** (`3`): 提交材料/费用: 普通原木 → 提交材料/费用: 橡木 *(说明: I hope these turn out nicely.)*

### `MelvorBase:SettingDownRoots` — 落地生根
- **奖励**：69 金币
  - **Step 0** (`0`): 提交材料/费用: 普通原木 → 提交材料/费用: 橡木 *(说明: I wonder what ever happened to this place?)*
  - **Step 1** (`1`): 提交材料/费用: 普通原木 → 提交材料/费用: 橡木 *(说明: I wonder what Clove might find for dinner.  X/X [Steel Arrows] - [Fletching Tab Link])*
  - **Step 2** (`2`): 提交材料/费用: 普通原木 → 提交材料/费用: 橡木 *(说明: This stuff grows worse than most weeds.  X/X [Ambervine Bush] - [Woodcutting Tab Link])*
  - **Step 3** (`3`): 提交材料/费用: 普通原木 → 提交材料/费用: 橡木 *(说明: Hopefully Petal hasn't severely poisoned the ground.  X/X  - [Farming Tab Link])*

### `MelvorBase:AGlitteringTrap` — 闪光的陷阱
- **奖励**：69 金币
  - **Step 0** (`0`): 提交材料/费用: 普通原木 → 提交材料/费用: 橡木 *(说明: Let's make sure these are sturdy enough to handle... whatever we're fighting.  X/X [Rune Spear] - [Fletching Tab Link])*
  - **Step 1** (`1`): 提交材料/费用: 普通原木 → 提交材料/费用: 橡木 *(说明: I feel like I'm arming Gol for war, I hope whatever it is goes down quickly.  X/X [Rune Javelin] - [Fletching Tab Link])*
  - **Step 2** (`2`): 提交材料/费用: 普通原木 → 提交材料/费用: 橡木 *(说明: Let's hope that payout is as good as he claims.)*
  - **Step 3** (`3`): 提交材料/费用: 普通原木 → 提交材料/费用: 橡木 *(说明: I'll make this extra messy, so it glows even brighter.)*

### `MelvorBase:TheFourSentries` — 四位哨兵
- **奖励**：69 金币
  - **Step 0** (`0`): 提交材料/费用: 普通原木 → 提交材料/费用: 橡木 *(说明: They're asking for stuff without even seeing me, now...)*
  - **Step 1** (`1`): 提交材料/费用: 普通原木 → 提交材料/费用: 橡木 *(说明: I'm sure this is what I need to do.)*
  - **Step 2** (`2`): 提交材料/费用: 普通原木 → 提交材料/费用: 橡木 *(说明: At least I know I'm helping her confidence.)*
  - **Step 3** (`3`): 提交材料/费用: 普通原木 → 提交材料/费用: 橡木 *(说明: You know, that old man makes a good point...)*

### `MelvorBase:TheSealedGrove` — 被封印的树林
- **奖励**：69 金币
  - **Step 0** (`0`): 提交材料/费用: 普通原木 → 提交材料/费用: 橡木 *(说明: These trees almost grow faster than I can chop them down!)*
  - **Step 1** (`1`): 提交材料/费用: 普通原木 → 提交材料/费用: 橡木 *(说明: Surely Gol will be able to handle... Whatever is in this forest.)*
  - **Step 2** (`2`): 提交材料/费用: 普通原木 → 提交材料/费用: 橡木 *(说明: This bait positively reeks, but that's kind of the point.)*
  - **Step 3** (`3`): 提交材料/费用: 普通原木 → 提交材料/费用: 橡木 *(说明: Rosemary is normally pretty pleasant. Will it really repel monsters with Petal's solution?)*
  - **Step 4** (`4`): 提交材料/费用: 普通原木 → 提交材料/费用: 橡木 *(说明: The runes the old man is asking for... This barrier seems like some nasty work.)*
