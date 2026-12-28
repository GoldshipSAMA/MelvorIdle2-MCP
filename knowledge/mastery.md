# Melvor Idle 2 技能专精公会（Mastery Guild）与专精任务总览

> 离线提取自 `MelvorBase.json`：覆盖全部 **25 项技能**、**3,405 个专精任务**、**175 个专精段位**与 **150 项永久段位加成**。
> **核心规划价值**：
> - 难度与点数：`Novice` (1pt) · `Easy` (2pt) · `Adept` (3pt) · `Intermediate` (5pt) · `Hard` (8pt) · `Expert` (12pt)
> - 段位阈值：Rank 1 (0%) → **Rank 2 (5%：几乎所有技能永久 +10% XP!)** → **Rank 3 (10%：核心效率质变，如采矿+5%双倍/烹饪+30熟练度/伐木+10%双倍伤害)** → **Rank 4 (20%：关键解锁)** → **Rank 5 (40%：额外工具带槽位 + 10% XP)** → Rank 6 (65%) → Rank 7 (100%)
> - **黄金法则**：在安排某技能长期挂机冲级前，先花 5–15 分钟顺手清掉该技能的 `Novice` / `Easy` 低门槛专精任务，即可白嫖 **Rank 2 (+10% XP)** 甚至 **Rank 3 效率加成**！

## 25 技能段位加成速查表

| 技能 | 任务数 | 总点数 | Rank 2 (5%) | Rank 3 (10%) | Rank 4 (20%) | Rank 5 (40%) |
|---|---|---|---|---|---|---|
| **灵巧** | 72 | 280 | (14pt) Agility.PercentXPGained +10.0% | (28pt) Agility.SkipObstacleChance +5.0% | (56pt) Coming Soon | (112pt) Agility.PercentXPGained +10.0%; Unlocks an extra Toolbelt Slot for this Skill |
| **星象学** | 135 | 569 | (28pt) Astrology.PercentXPGained +10.0% | (57pt) Astrology.PercentEventChance +25.0%, Astrology.PercentEventChance +25.0% | (114pt) You gain the ability to observe rare Aurora events while training Combat or Non-Combat Skills, excluding Farming and Ranching. | (228pt) Astrology.PercentXPGained +10.0%; Unlocks an extra Toolbelt Slot for this Skill |
| **攻击** | 160 | 551 | (28pt) Attack.PercentXPGained +10.0% | (55pt) Combat.PercentCombatStatValue(StabAttackBonus) +8.0%, Combat.PercentCombatStatValue(SlashAttackBonus) +8.0%, Combat.PercentCombatStatValue(CrushAttackBonus) +8.0%, Combat.PercentCombatStatValue(BlockAttackBonus) +8.0% | (110pt) Combat.PercentEvasionRating -10.0%, Combat.PercentEvasionRating -10.0% | (220pt) Attack.PercentXPGained +10.0%, Combat.MinHitBasedOnMaxHit(Melee) +0.05 |
| **猎物加工** | 111 | 347 | (17pt) Beastcrafting.PercentXPGained +10.0% | (35pt) Beastcrafting.DoublingChance +5.0%, Beastcrafting.PreservationChance +3.0% | (69pt) Coming Soon | (139pt) Beastcrafting.PercentXPGained +10.0%; Unlocks an extra Toolbelt Slot for this Skill |
| **烹饪** | 144 | 440 | (22pt) Cooking.PercentXPGained +10.0% | (44pt) Cooking.FlatProficiency +30 | (88pt) Recipe Bases can now be purchased from the [img height=1.25em]res://Assets/Icons/Shop_64.png Shop. | (176pt) Cooking.PercentXPGained +10.0%; Unlocks an extra Toolbelt Slot for this Skill |
| **制造** | 133 | 375 | (19pt) Crafting.PercentXPGained +10.0% | (38pt) Crafting.FlatProductQuantity(LeatherTanning) +1 | (75pt) Unlocks Cedric's Crafting Counter in the [img height=1.25em]res://Assets/Icons/Shop_64.png Shop (Crafting) | (150pt) Crafting.PercentXPGained +10.0%; Unlocks an extra Toolbelt Slot for this Skill Unlocks Tan's Tanning Emporium in the [img height=1.25em]res://Assets/Icons/Shop_64.png Shop (Crafting) |
| **防御** | 204 | 696 | (35pt) Defence.PercentXPGained +10.0% | (70pt) Combat.PercentEvasionRating +15.0%, Combat.PercentProtectionRating +5.0% | (139pt) Combat.PercentAccuracyRating -10.0%, Combat.PercentAccuracyRating -10.0% | (278pt) Defence.PercentXPGained +10.0%; Another bonus coming soon |
| **农务** | 122 | 411 | (21pt) Farming.PercentXPGained +10.0% | (41pt) Farming.PercentProductQuantity(CompostBins) +50.0% | (82pt) Coming Soon | (164pt) Farming.PercentXPGained +10.0%; Unlocks an extra Toolbelt Slot for this Skill |
| **生火** | 63 | 215 | (11pt) Firemaking.PercentXPGained +10.0% | (22pt) Firemaking.DoublingChance +5.0%, Firemaking.PreservationChance +5.0% | (43pt) Coming Soon | (86pt) Firemaking.PercentXPGained +10.0%; Unlocks an extra Toolbelt Slot for this Skill |
| **钓鱼** | 116 | 361 | (18pt) Fishing.PercentXPGained +10.0% | (36pt) Fishing.DoublingChance +10.0%, Fishing.IncreasedSpecialProductChance +25.0% | (72pt) Unlocks the Priority Fishing mechanic. Coming Soon - Unlocks the Secret Cove Fishing Location | (144pt) Fishing.PercentXPGained +10.0%; Unlocks an extra Toolbelt Slot for this Skill |
| **弓匠** | 120 | 326 | (16pt) Fletching.PercentXPGained +10.0% | (33pt) Fletching.DoublingChance +5.0%, Fletching.PreservationChance +5.0% | (65pt) Fletching.FlatProductQuantity(Arrows) +1, Fletching.FlatProductQuantity(Javelins) +1; Unlocks Finn's Fletching Factorium in the [img height=1.25em]res://Assets/Icons/Shop_64.png Shop (Fletching) | (130pt) Fletching.PercentXPGained +10.0%, Fletching.FlatProductQuantity(Bolts) +1, Fletching.FlatProductQuantity(Boomerangs) +1; Unlocks an extra Toolbelt Slot for this Skill |
| **草药学** | 209 | 576 | (29pt) Herblore.PercentXPGained +10.0% | (58pt) Herblore.DoublingChance +5.0%, Herblore.PreservationChance +3.0% | (115pt) Coming Soon - Unlocks Potion Decanter | (230pt) Herblore.PercentXPGained +10.0%; Unlocks an extra Toolbelt Slot for this Skill Coming Soon - Unlocks Potion Purifier |
| **生命值** | 112 | 352 | (18pt) Hitpoints.PercentXPGained +10.0% | (35pt) FoodPreservationChance +8.0% | (70pt) Coming Soon | (141pt) Hitpoints.PercentXPGained +10.0%; Another bonus coming soon |
| **狩猎** | 129 | 477 | (24pt) Hunting.PercentXPGained +10.0% | (48pt) Hunting.FlatTrappingSuccessChance +5.0% | (95pt) Hunting.PercentSurveyInterval -50.0%; Unlocks Higrad's Hunting Hall in the [img height=1.25em]res://Assets/Icons/Shop_64.png Shop (Hunting) | (191pt) Hunting.PercentXPGained +10.0%, Hunting.PreservationChance +10.0%, Hunting.DoublingChance +10.0%; Unlocks an extra Toolbelt Slot for this Skill |
| **魔法** | 184 | 693 | (35pt) Magic.PercentXPGained +10.0% | (69pt) Combat.PercentCombatStatValue(OffensiveAttackBonus) +8.0%, Combat.PercentCombatStatValue(DefensiveAttackBonus) +8.0%, Combat.FlatCombatStatValue(MagicDamageBonus) +0.08 | (139pt) Combat.RunePreservationChance +8.0% | (277pt) Magic.PercentXPGained +10.0%; Another bonus coming soon |
| **采矿** | 98 | 341 | (17pt) Mining.PercentXPGained +10.0% | (34pt) Mining.DoublingChance +5.0% | (68pt) Coming Soon | (136pt) Mining.PercentXPGained +10.0%; Unlocks an extra Toolbelt Slot for this Skill |
| **祝祭** | 133 | 408 | (20pt) Prayer.PercentXPGained +10.0% | (41pt) Combat.CostPreservationChance +8.0% | (82pt) Bank.PercentReward +25.0% | (163pt) Prayer.PercentXPGained +10.0%; Coming Soon |
| **畜牧** | 136 | 512 | (26pt) Ranching.PercentXPGained +10.0% | (51pt) Ranching.DoublingChance +10.0% | (102pt) Ranching.PercentMaintenanceInterval +1, Ranching.PercentFoodConsumptionInterval +1 | (205pt) Ranching.PercentXPGained +10.0%, Ranching.PercentLifespanInterval +50.0%; Unlocks an extra Toolbelt Slot for this Skill |
| **远程** | 187 | 708 | (35pt) Ranged.PercentXPGained +10.0% | (71pt) Combat.PercentCombatStatValue(AccurateAttackBonus) +8.0%, Combat.PercentCombatStatValue(PowerfulAttackBonus) +8.0%, Combat.PercentCombatStatValue(LongRangeAttackBonus) +8.0% | (142pt) Combat.AmmoPreservationChance +8.0% | (283pt) Ranged.PercentXPGained +10.0%; Another bonus coming soon |
| **符文锻造** | 77 | 293 | (15pt) Runecrafting.PercentXPGained +10.0% | (29pt) Runecrafting.FlatProductQuantity(RunecraftingElementalRunes) +2 | (59pt) You can now create Rune Packs | (117pt) Runecrafting.PercentXPGained +10.0%, Runecrafting.FlatProductQuantity(RunecraftingElementalRunes) +1, Runecrafting.FlatProductQuantity(RunecraftingSecondaryRunes) +1; Unlocks an extra Toolbelt Slot for this Skill |
| **屠杀者** | 103 | 348 | (17pt) Slayer.PercentXPGained +10.0% | (35pt) Combat.PercentMaxHit +8.0% | (70pt) (COMING SOON) You gain access to Superior Slayer Enemies which grant much larger Slayer rewards. | (139pt) Slayer.PercentXPGained +10.0%; All Slayer Masters gain an extra Task Blocking slot. Another bonus coming soon. |
| **锻造** | 86 | 294 | (15pt) Smithing.PercentXPGained +10.0% | (29pt) Smithing.DoublingChance +5.0%, Smithing.PreservationChance +5.0% | (59pt) Coming Soon | (118pt) Smithing.PercentXPGained +10.0%, Smithing.PercentInterval(Smelting) -20.0%; Unlocks an extra Toolbelt Slot for this Skill |
| **力量** | 135 | 393 | (20pt) Strength.PercentXPGained +10.0% | (39pt) Combat.PercentCombatStatValue(MeleeStrengthBonus) +6.0%, Combat.PercentCombatStatValue(RangedStrengthBonus) +6.0% | (79pt) Combat.PercentCombatStatValue(Armour) -10.0%, Combat.PercentCombatStatValue(Armour) -10.0% | (157pt) Strength.PercentXPGained +10.0%, Combat.PercentPowerRating(Melee) +15.0%, Combat.PercentPowerRating(Ranged) +15.0% |
| **扒窃** | 171 | 529 | (26pt) Thieving.PercentXPGained +10.0% | (53pt) Thieving.FlatStealth +60 | (106pt) Thieving.FlatFortune +40, Thieving.PercentRareLootChance +50.0% | (212pt) Thieving.PercentXPGained +10.0%; Unlocks an extra Toolbelt Slot for this Skill |
| **伐木** | 113 | 413 | (21pt) Woodcutting.PercentXPGained +10.0% | (41pt) Woodcutting.DoubleDamageChance +10.0% | (83pt) Woodcutting.FlatOnHitItemQuantity(BirdNest) +1, Woodcutting.FlatOnHitItemQuantity(EagleNest) +1 | (165pt) Woodcutting.PercentXPGained +10.0%, Woodcutting.PercentMaxHealth -20.0%; Unlocks an extra Toolbelt Slot for this Skill |

## 各技能速刷专精任务示例（Novice / Easy，完整 3,405 项请调用 `get_mastery_tasks`）

### 灵巧（Agility，共 72 任务 / 280 点，Rank 2 需 14 点，Rank 3 需 28 点）

- `[Novice +1pt]` 条件:灵巧 Lv.10 (`AgilityTask1`)
- `[Novice +1pt]` 条件:灵巧技巧 跳跃 Lv.5 (`AgilityTask12`)
- `[Novice +1pt]` 条件:灵巧技巧 躲避 Lv.5 (`AgilityTask17`)
- `[Novice +1pt]` 条件:灵巧技巧 平衡 Lv.5 (`AgilityTask22`)
- `[Novice +1pt]` 条件:灵巧技巧 绳降 Lv.5 (`AgilityTask27`)
- `[Novice +1pt]` 条件:AgilityItemGained: 150× 灵巧印记 (`AgilityTask42`)
- `[Novice +1pt]` 条件:AgilityItemGained: 2,500× 竞技场奖励代币 (`AgilityTask48`)
- `[Novice +1pt]` 条件:完成灵巧赛道 竞技场1 30 次 (`AgilityTask53`)
- `[Novice +1pt]` 条件:完成灵巧赛道 竞技场2 30 次 (`AgilityTask55`)
- `[Novice +1pt]` 条件:完成灵巧赛道 竞技场3 20 次 (`AgilityTask58`)

### 星象学（Astrology，共 135 任务 / 569 点，Rank 2 需 28 点，Rank 3 需 57 点）

- `[Novice +1pt]` 条件:星象学 Lv.10 (`AstrologyTask1`)
- `[Novice +1pt]` 条件:星象学 特鲁斯 解锁次节点 ≥ 2 (`AstrologyTask103`)
- `[Novice +1pt]` 条件:星象学 奇米康 解锁次节点 ≥ 2 (`AstrologyTask111`)
- `[Novice +1pt]` 条件:星象学观测 星落 1 次 (`AstrologyTask119`)
- `[Novice +1pt]` 条件:星象学观测 陨石雨 1 次 (`AstrologyTask129`)
- `[Novice +1pt]` 条件:AstrologyTotalMinorNodesUnlocked ≥ 8 (`AstrologyTask13`)
- `[Novice +1pt]` 条件:星象学 狄德利 解锁次节点 ≥ 2 (`AstrologyTask23`)
- `[Novice +1pt]` 条件:星象学 泰拉 解锁次节点 ≥ 2 (`AstrologyTask31`)
- `[Novice +1pt]` 条件:星象学 艾美利亚 解锁次节点 ≥ 2 (`AstrologyTask39`)
- `[Novice +1pt]` 条件:星象学 塞迪尔 解锁次节点 ≥ 2 (`AstrologyTask47`)

### 攻击（Attack，共 160 任务 / 551 点，Rank 2 需 28 点，Rank 3 需 55 点）

- `[Novice +1pt]` 装备物品 近战护符 (`AmuletOfMelee`) (`AttackTask144`)
- `[Novice +1pt]` 条件:攻击 Lv.10 (`AttackTask3`)
- `[Novice +1pt]` 击杀 1× 毒液女王凯西斯 [近战] (`AttackTask117`)
- `[Novice +1pt]` 击杀 20× 战斗等级 94–99 的敌人（敌人使用 近战） [近战] (`AttackTask76`)
- `[Novice +1pt]` 击杀 30× 战斗等级 80–89 的敌人（敌人使用 魔法） [近战] (`AttackTask103`)
- `[Novice +1pt]` 击杀 30× 战斗等级 90–94 的敌人（敌人使用 魔法） [近战] (`AttackTask107`)
- `[Novice +1pt]` 击杀 30× 战斗等级 94–99 的敌人（敌人使用 魔法） [近战] (`AttackTask112`)
- `[Novice +1pt]` 击杀 30× 战斗等级 70–79 的敌人（敌人使用 魔法） [近战] (`AttackTask99`)
- `[Novice +1pt]` 击杀 40× 战斗等级 90–94 的敌人（敌人使用 远程） [近战] (`AttackTask35`)
- `[Novice +1pt]` 击杀 40× 战斗等级 94–99 的敌人（敌人使用 远程） [近战] (`AttackTask40`)

### 猎物加工（Beastcrafting，共 111 任务 / 347 点，Rank 2 需 17 点，Rank 3 需 35 点）

- `[Novice +1pt]` 条件:猎物加工 Lv.10 (`BeastcraftingTask7`)
- `[Novice +1pt]` 猎物加工 完成步骤 100 次 (`BeastcraftingTask103`)
- `[Novice +1pt]` 猎物加工 完成步骤 100 次 (`BeastcraftingTask107`)
- `[Novice +1pt]` 猎物加工 完成步骤 100 次 (`BeastcraftingTask70`)
- `[Novice +1pt]` 猎物加工 完成步骤 100 次 (`BeastcraftingTask73`)
- `[Novice +1pt]` 猎物加工 完成步骤 100 次 (`BeastcraftingTask76`)
- `[Novice +1pt]` 猎物加工 完成步骤 100 次 (`BeastcraftingTask79`)
- `[Novice +1pt]` 猎物加工 完成步骤 100 次 (`BeastcraftingTask82`)
- `[Novice +1pt]` 猎物加工 完成步骤 100 次 (`BeastcraftingTask85`)
- `[Novice +1pt]` 猎物加工 完成步骤 100 次 (`BeastcraftingTask88`)

### 烹饪（Cooking，共 144 任务 / 440 点，Rank 2 需 22 点，Rank 3 需 44 点）

- `[Novice +1pt]` 条件:烹饪 Lv.10 (`CookingTask1`)
- `[Novice +1pt]` 烹饪 50× 金枪鱼鲨鱼寿司 (`CookingTask112`)
- `[Novice +1pt]` 烹饪 50× 闪光汤 (`CookingTask127`)
- `[Novice +1pt]` 烹饪 60× 南瓜馅饼 (`CookingTask81`)
- `[Novice +1pt]` 烹饪 70× 蔬菜寿司 (`CookingTask115`)
- `[Novice +1pt]` 烹饪 80× 闪光寿司 (`CookingTask110`)
- `[Novice +1pt]` 烹饪 85× 金枪鱼三明治 (`CookingTask38`)
- `[Novice +1pt]` 烹饪 90× 龙虾三明治 (`CookingTask36`)
- `[Novice +1pt]` 烹饪 90× 蔬菜汤 (`CookingTask97`)
- `[Novice +1pt]` 烹饪 100× 鲑鱼寿司 (`CookingTask106`)

### 制造（Crafting，共 133 任务 / 375 点，Rank 2 需 19 点，Rank 3 需 38 点）

- `[Novice +1pt]` 条件:CraftingItemGained: 400× 黄宝石 (`CraftingTask1`)
- `[Novice +1pt]` 条件:CraftingItemGained: 250× 绿宝石 (`CraftingTask10`)
- `[Novice +1pt]` 条件:CraftingItemGained: 300× 基础网 (`CraftingTask101`)
- `[Novice +1pt]` 条件:CraftingItemGained: 250× 加固网 (`CraftingTask102`)
- `[Novice +1pt]` 条件:CraftingItemGained: 125× 强化网 (`CraftingTask104`)
- `[Novice +1pt]` 条件:CraftingItemGained: 150× 基础大型捕鸟用具 (`CraftingTask108`)
- `[Novice +1pt]` 条件:CraftingItemGained: 120× 加固大型捕鸟用具 (`CraftingTask109`)
- `[Novice +1pt]` 条件:CraftingItemGained: 75× 强化大型捕鸟用具 (`CraftingTask111`)
- `[Novice +1pt]` 条件:CraftingItemGained: 100× 基础陷阱坑 (`CraftingTask115`)
- `[Novice +1pt]` 条件:CraftingItemGained: 75× 加固陷阱坑 (`CraftingTask116`)

### 防御（Defence，共 204 任务 / 696 点，Rank 2 需 35 点，Rank 3 需 70 点）

- `[Novice +1pt]` 条件:防御 Lv.10 (`DefenceTask3`)
- `[Novice +1pt]` 击杀 10× 战斗等级 90–94 的敌人 [Defensive] (`DefenceTask102`)
- `[Novice +1pt]` 击杀 10× 战斗等级 95–99 的敌人 [Defensive] (`DefenceTask106`)
- `[Novice +1pt]` 击杀 10× 战斗等级 90–94 的敌人 [格挡] (`DefenceTask34`)
- `[Novice +1pt]` 击杀 10× 战斗等级 95–99 的敌人 [格挡] (`DefenceTask38`)
- `[Novice +1pt]` 击杀 10× 战斗等级 90–94 的敌人 [LongRange] (`DefenceTask68`)
- `[Novice +1pt]` 击杀 10× 战斗等级 95–99 的敌人 [LongRange] (`DefenceTask72`)
- `[Novice +1pt]` 击杀 20× 战斗等级 40–49 的敌人 [格挡] (`DefenceTask19`)
- `[Novice +1pt]` 击杀 20× 战斗等级 50–59 的敌人 [格挡] (`DefenceTask22`)
- `[Novice +1pt]` 击杀 20× 战斗等级 60–69 的敌人 [格挡] (`DefenceTask25`)

### 农务（Farming，共 122 任务 / 411 点，Rank 2 需 21 点，Rank 3 需 41 点）

- `[Novice +1pt]` 条件:农务 Lv.10 (`FarmingTask1`)
- `[Novice +1pt]` 条件:FarmingItemGained: 1,000× 洋葱 (`FarmingTask10`)
- `[Novice +1pt]` 条件:FarmingItemGained: 900× 生菜 (`FarmingTask13`)
- `[Novice +1pt]` 条件:FarmingItemGained: 800× 草莓 (`FarmingTask16`)
- `[Novice +1pt]` 条件:FarmingItemGained: 700× 大蒜 (`FarmingTask19`)
- `[Novice +1pt]` 条件:FarmingItemGained: 400× 玉米 (`FarmingTask22`)
- `[Novice +1pt]` 条件:FarmingItemGained: 200× 西瓜 (`FarmingTask25`)
- `[Novice +1pt]` 条件:FarmingItemGained: 250× 活血草 (`FarmingTask29`)
- `[Novice +1pt]` 条件:FarmingItemGained: 400× 胡萝卜 (`FarmingTask33`)
- `[Novice +1pt]` 条件:FarmingItemGained: 100× 南瓜 (`FarmingTask38`)

### 生火（Firemaking，共 63 任务 / 215 点，Rank 2 需 11 点，Rank 3 需 22 点）

- `[Novice +1pt]` 条件:生火 Lv.10 (`FiremakingTask1`)
- `[Novice +1pt]` 条件:FiremakingItemGained: 250× 焦炭 (`FiremakingTask43`)
- `[Novice +1pt]` 条件:FiremakingItemGained: 500× 灰烬 (`FiremakingTask48`)
- `[Novice +1pt]` 条件:FiremakingItemGained: 100× 煤烟 (`FiremakingTask53`)
- `[Novice +1pt]` 条件:FiremakingItemGained: 1× 煤渣 (`FiremakingTask58`)
- `[Novice +1pt]` 生火燃烧 50× 红杉木 (`FiremakingTask38`)
- `[Novice +1pt]` 生火燃烧 100× 桃花心木 (`FiremakingTask22`)
- `[Novice +1pt]` 生火燃烧 100× 紫衫木 (`FiremakingTask25`)
- `[Novice +1pt]` 生火燃烧 100× 魔法木 (`FiremakingTask29`)
- `[Novice +1pt]` 生火燃烧 100× 硬橡木 (`FiremakingTask33`)

### 钓鱼（Fishing，共 116 任务 / 361 点，Rank 2 需 18 点，Rank 3 需 36 点）

- `[Novice +1pt]` 条件:钓鱼 Lv.10 (`FishingTask1`)
- `[Novice +1pt]` 条件:FishingItemGained: 1× 珍珠蛤 (`FishingTask76`)
- `[Novice +1pt]` 条件:FishingItemGained: 1× 生锈的古代匕首 (`FishingTask82`)
- `[Novice +1pt]` 条件:FishingItemGained: 1× 柠檬宝箱 (`FishingTask88`)
- `[Novice +1pt]` 条件:FishingItemGained: 1× 海草丛 (`FishingTask92`)
- `[Novice +1pt]` 条件:FishingItemGained: 1× 坚固的网 (`FishingTask96`)
- `[Novice +1pt]` 钓鱼 50× 鲨鱼湾 (`FishingTask56`)
- `[Novice +1pt]` 钓鱼 50× 丰饶珊瑚礁 (`FishingTask60`)
- `[Novice +1pt]` 钓鱼 50× 金枪鱼洄游区 (`FishingTask64`)
- `[Novice +1pt]` 钓鱼 50× 阳光水域 (`FishingTask68`)

### 弓匠（Fletching，共 120 任务 / 326 点，Rank 2 需 16 点，Rank 3 需 33 点）

- `[Novice +1pt]` 条件:FletchingItemGained: 100× 普通弓 (`FletchingTask1`)
- `[Novice +1pt]` 条件:FletchingItemGained: 60× 魔法木弓 (`FletchingTask10`)
- `[Novice +1pt]` 条件:FletchingItemGained: 900× 绿宝石弩箭 (`FletchingTask102`)
- `[Novice +1pt]` 条件:FletchingItemGained: 850× 钻石弩箭 (`FletchingTask105`)
- `[Novice +1pt]` 条件:FletchingItemGained: 800× 翡翠弩箭 (`FletchingTask110`)
- `[Novice +1pt]` 条件:弓匠 Lv.10 (`FletchingTask122`)
- `[Novice +1pt]` 条件:FletchingItemGained: 55× 红杉木弓 (`FletchingTask13`)
- `[Novice +1pt]` 条件:FletchingItemGained: 1,750× 柳木回旋镖 (`FletchingTask16`)
- `[Novice +1pt]` 条件:FletchingItemGained: 1,750× 枫木回旋镖 (`FletchingTask19`)
- `[Novice +1pt]` 条件:FletchingItemGained: 1,200× 魔法木回旋镖 (`FletchingTask22`)

### 草药学（Herblore，共 209 任务 / 576 点，Rank 2 需 29 点，Rank 3 需 58 点）

- `[Novice +1pt]` 条件:草药学 Lv.10 (`HerbloreTask7`)
- `[Novice +1pt]` 草药学 触发保留 25× 巴伦托尔草 (`HerbloreTask67`)
- `[Novice +1pt]` 草药学 触发保留 50× 潘利尔草 (`HerbloreTask44`)
- `[Novice +1pt]` 草药学 触发保留 50× 酸模草 (`HerbloreTask46`)
- `[Novice +1pt]` 草药学 触发保留 50× 曼塔里姆草 (`HerbloreTask48`)
- `[Novice +1pt]` 草药学 触发保留 50× 诺梅尔草 (`HerbloreTask51`)
- `[Novice +1pt]` 草药学 触发保留 50× 奥克西利姆草 (`HerbloreTask54`)
- `[Novice +1pt]` 草药学 触发保留 50× 斯波里尔草 (`HerbloreTask58`)
- `[Novice +1pt]` 草药学 触发保留 50× 拉克斯草 (`HerbloreTask62`)
- `[Novice +1pt]` 草药学酿造 250× SuperHuntingPotion [Potency2] (`HerbloreTask140`)

### 生命值（Hitpoints，共 112 任务 / 352 点，Rank 2 需 18 点，Rank 3 需 35 点）

- `[Novice +1pt]` 装备物品 大哥布林斗篷 (`HobgolbinChiefCape`) (`HitpointsTask107`)
- `[Novice +1pt]` 条件:生命值 Lv.10 (`HitpointsTask3`)
- `[Novice +1pt]` 通过状态 流血 造成伤害 3,000（战斗等级 25–49 的敌人） (`HitpointsTask75`)
- `[Novice +1pt]` 生命偷取回复 5,000（战斗等级 25–49 的敌人） (`HitpointsTask60`)
- `[Novice +1pt]` 造成总伤害 9,000（战斗等级 1–9 的敌人） (`HitpointsTask9`)
- `[Novice +1pt]` 通过状态 流血 造成伤害 10,000（战斗等级 50–74 的敌人） (`HitpointsTask78`)
- `[Novice +1pt]` 造成总伤害 20,000（战斗等级 10–19 的敌人） (`HitpointsTask11`)
- `[Novice +1pt]` 造成总伤害 20,000（战斗等级 20–29 的敌人） (`HitpointsTask14`)
- `[Novice +1pt]` 生命偷取回复 20,000（战斗等级 50–74 的敌人） (`HitpointsTask63`)
- `[Novice +1pt]` 自动进食回复 20,000（战斗等级 1–24 的敌人） (`HitpointsTask90`)

### 狩猎（Hunting，共 129 任务 / 477 点，Rank 2 需 24 点，Rank 3 需 48 点）

- `[Novice +1pt]` 条件:狩猎 Lv.10 (`HuntingTask1`)
- `[Novice +1pt]` 条件:狩猎图鉴 1 种动物达到 Lv.5 (`HuntingTask7`)
- `[Novice +1pt]` 狩猎捕获 5× 鹰身女妖 [零失败] (`HuntingTask101`)
- `[Novice +1pt]` 狩猎捕获 5× 漆黑獠牙蜘蛛 [零失败] (`HuntingTask105`)
- `[Novice +1pt]` 狩猎捕获 5× 疤颚兽 [零失败] (`HuntingTask109`)
- `[Novice +1pt]` 狩猎捕获 5× 幽灵 [零失败] (`HuntingTask114`)
- `[Novice +1pt]` 狩猎捕获 5× 狮鹫 [零失败] (`HuntingTask119`)
- `[Novice +1pt]` 狩猎捕获 5× 灌木地兔 [零失败] (`HuntingTask92`)
- `[Novice +1pt]` 狩猎捕获 5× 野猪 [零失败] (`HuntingTask95`)
- `[Novice +1pt]` 狩猎捕获 5× 绿蟾蜍 [零失败] (`HuntingTask98`)

### 魔法（Magic，共 184 任务 / 693 点，Rank 2 需 35 点，Rank 3 需 69 点）

- `[Novice +1pt]` 装备物品 魔法护符 (`AmuletOfMagic`) (`MagicTask155`)
- `[Novice +1pt]` 条件:魔法 Lv.10 (`MagicTask3`)
- `[Novice +1pt]` 击杀 1× 大哥布林首领格尔巴克 [魔法] (`MagicTask117`)
- `[Novice +1pt]` 77s 内击杀 1× 熔岩巨兽玛格摩尔 (`MagicTask140`)
- `[Novice +1pt]` 击杀 20× 战斗等级 94–99 的敌人（敌人使用 魔法） [魔法] (`MagicTask76`)
- `[Novice +1pt]` 击杀 30× 战斗等级 80–89 的敌人（敌人使用 远程） [魔法] (`MagicTask103`)
- `[Novice +1pt]` 击杀 30× 战斗等级 90–94 的敌人（敌人使用 远程） [魔法] (`MagicTask107`)
- `[Novice +1pt]` 击杀 30× 战斗等级 94–99 的敌人（敌人使用 远程） [魔法] (`MagicTask112`)
- `[Novice +1pt]` 击杀 30× 战斗等级 94–99 的敌人（敌人使用 近战） [魔法] (`MagicTask40`)
- `[Novice +1pt]` 击杀 30× 战斗等级 70–79 的敌人（敌人使用 魔法） [魔法] (`MagicTask63`)

### 采矿（Mining，共 98 任务 / 341 点，Rank 2 需 17 点，Rank 3 需 34 点）

- `[Novice +1pt]` 条件:采矿 Lv.10 (`MiningTask1`)
- `[Novice +1pt]` 条件:MiningItemGained: 1× 晶洞石 (`MiningTask92`)
- `[Novice +1pt]` 采矿 150× 黄宝石矿脉 (`MiningTask55`)
- `[Novice +1pt]` 采矿 150× 蓝宝石矿脉 (`MiningTask58`)
- `[Novice +1pt]` 采矿 150× 绿宝石矿脉 (`MiningTask64`)
- `[Novice +1pt]` 采矿 150× 钻石矿脉 (`MiningTask68`)
- `[Novice +1pt]` 采矿 150× 红宝石矿脉 (`MiningTask78`)
- `[Novice +1pt]` 采矿 250× 陶土 (`MiningTask10`)
- `[Novice +1pt]` 采矿 250× 铜矿石 (`MiningTask13`)
- `[Novice +1pt]` 采矿 250× 符文精华 (`MiningTask16`)

### 祝祭（Prayer，共 133 任务 / 408 点，Rank 2 需 20 点，Rank 3 需 41 点）

- `[Novice +1pt]` 条件:CombatItemGained: 250× 骨头 (`PrayerTask101`)
- `[Novice +1pt]` 条件:CombatItemGained: 125× 大型骨头 (`PrayerTask104`)
- `[Novice +1pt]` 条件:CombatItemGained: 63× 巨型骨头 (`PrayerTask107`)
- `[Novice +1pt]` 条件:CombatItemGained: 150× 祝福原木 (`PrayerTask111`)
- `[Novice +1pt]` 条件:CombatItemGained: 125× 祝福橡木 (`PrayerTask114`)
- `[Novice +1pt]` 条件:CombatItemGained: 100× 祝福柳木 (`PrayerTask117`)
- `[Novice +1pt]` 条件:CombatItemGained: 125× 小型龙骨 (`PrayerTask121`)
- `[Novice +1pt]` 条件:CombatItemGained: 38× 大型龙骨 (`PrayerTask125`)
- `[Novice +1pt]` 条件:CombatItemGained: 60× 血灰烬 (`PrayerTask130`)
- `[Novice +1pt]` 条件:祝祭 Lv.10 (`PrayerTask3`)

### 畜牧（Ranching，共 136 任务 / 512 点，Rank 2 需 26 点，Rank 3 需 51 点）

- `[Novice +1pt]` 条件:畜牧 Lv.10 (`RanchingTask1`)
- `[Novice +1pt]` 条件:RanchingItemGained: 750× 面包虫 (`RanchingTask100`)
- `[Novice +1pt]` 条件:RanchingItemGained: 800× 蜂蜜 (`RanchingTask105`)
- `[Novice +1pt]` 条件:RanchingItemGained: 900× 丝线 (`RanchingTask110`)
- `[Novice +1pt]` 条件:RanchingItemGained: 150× 马鹿角 (`RanchingTask125`)
- `[Novice +1pt]` 条件:畜牧 鸡肉 RanchingAnimalTimeSpentAliveStatistic ≥ 100 (`RanchingTask142`)
- `[Novice +1pt]` 条件:畜牧 奶牛 RanchingAnimalTimeSpentAliveStatistic ≥ 85 (`RanchingTask147`)
- `[Novice +1pt]` 条件:畜牧 绵羊 RanchingAnimalTimeSpentAliveStatistic ≥ 85 (`RanchingTask152`)
- `[Novice +1pt]` 条件:畜牧 猪 RanchingAnimalTimeSpentAliveStatistic ≥ 90 (`RanchingTask157`)
- `[Novice +1pt]` 条件:畜牧 蜜蜂 RanchingAnimalTimeSpentAliveStatistic ≥ 375 (`RanchingTask162`)

### 远程（Ranged，共 187 任务 / 708 点，Rank 2 需 35 点，Rank 3 需 71 点）

- `[Novice +1pt]` 装备物品 远程护符 (`AmuletOfRanged`) (`RangedTask157`)
- `[Novice +1pt]` 条件:远程 Lv.10 (`RangedTask3`)
- `[Novice +1pt]` 击杀 1× 墓地腐化者莫吉斯 [远程] (`RangedTask117`)
- `[Novice +1pt]` 击杀 20× 战斗等级 94–99 的敌人（敌人使用 近战） [远程] (`RangedTask112`)
- `[Novice +1pt]` 击杀 20× 战斗等级 94–99 的敌人（敌人使用 远程） [远程] (`RangedTask76`)
- `[Novice +1pt]` 击杀 30× 战斗等级 80–89 的敌人（敌人使用 近战） [远程] (`RangedTask103`)
- `[Novice +1pt]` 击杀 30× 战斗等级 90–94 的敌人（敌人使用 近战） [远程] (`RangedTask107`)
- `[Novice +1pt]` 击杀 30× 战斗等级 90–94 的敌人（敌人使用 魔法） [远程] (`RangedTask35`)
- `[Novice +1pt]` 击杀 30× 战斗等级 94–99 的敌人（敌人使用 魔法） [远程] (`RangedTask40`)
- `[Novice +1pt]` 击杀 30× 战斗等级 70–79 的敌人（敌人使用 远程） [远程] (`RangedTask63`)

### 符文锻造（Runecrafting，共 77 任务 / 293 点，Rank 2 需 15 点，Rank 3 需 29 点）

- `[Novice +1pt]` 条件:RunecraftingItemGained: 2,500× 大气符文 (`RunecraftingTask1`)
- `[Novice +1pt]` 条件:RunecraftingItemGained: 2,500× 大地符文 (`RunecraftingTask11`)
- `[Novice +1pt]` 条件:RunecraftingItemGained: 2,500× 火焰符文 (`RunecraftingTask16`)
- `[Novice +1pt]` 条件:RunecraftingItemGained: 2,500× 流水符文 (`RunecraftingTask6`)
- `[Novice +1pt]` 条件:符文锻造 Lv.10 (`RunecraftingTask72`)
- `[Novice +1pt]` 符文锻造 制作 45× [RunecraftingBattlestaves] (`RunecraftingTask43`)
- `[Novice +1pt]` 符文锻造 制作 50× [RunecraftingFuryStaves] (`RunecraftingTask56`)
- `[Novice +1pt]` 符文锻造 制作 60× [RunecraftingBattlewands] (`RunecraftingTask40`)
- `[Novice +1pt]` 符文锻造 制作 60× [RunecraftingFuryWands] (`RunecraftingTask52`)
- `[Novice +1pt]` 符文锻造 制作 75× [RunecraftingMysticWands] (`RunecraftingTask46`)

### 屠杀者（Slayer，共 103 任务 / 348 点，Rank 2 需 17 点，Rank 3 需 35 点）

- `[Novice +1pt]` 条件:屠杀者大师 阿莱维娅 完成任务 ≥ 1 (`SlayerTask11`)
- `[Novice +1pt]` 条件:屠杀者大师 萨茨加 完成任务 ≥ 1 (`SlayerTask13`)
- `[Novice +1pt]` 条件:屠杀者大师 菲尔斯 完成任务 ≥ 1 (`SlayerTask16`)
- `[Novice +1pt]` 条件:屠杀者大师 加兰 完成任务 ≥ 1 (`SlayerTask19`)
- `[Novice +1pt]` 条件:屠杀者大师 汉斯 完成任务 ≥ 1 (`SlayerTask22`)
- `[Novice +1pt]` 条件:屠杀者大师 费里肯 完成任务 ≥ 1 (`SlayerTask26`)
- `[Novice +1pt]` 条件:屠杀者 Lv.10 (`SlayerTask3`)
- `[Novice +1pt]` 条件:屠杀者大师 特尔布兰 完成任务 ≥ 1 (`SlayerTask30`)
- `[Novice +1pt]` 条件:屠杀者大师 玛莉亚贝尔 完成任务 ≥ 1 (`SlayerTask34`)
- `[Novice +1pt]` 条件:屠杀者大师 泽奥斯 完成任务 ≥ 1 (`SlayerTask39`)

### 锻造（Smithing，共 86 任务 / 294 点，Rank 2 需 15 点，Rank 3 需 29 点）

- `[Novice +1pt]` 条件:锻造 Lv.10 (`SmithingTask94`)
- `[Novice +1pt]` 锻造 触发保留 50× 龙岩锭 (`SmithingTask77`)
- `[Novice +1pt]` 锻造 触发保留 60× 黎明钢锭 (`SmithingTask62`)
- `[Novice +1pt]` 锻造 触发保留 70× 符文锭 (`SmithingTask48`)
- `[Novice +1pt]` 锻造 触发保留 80× 精金锭 (`SmithingTask37`)
- `[Novice +1pt]` 锻造 跳过步骤 250 次 (`SmithingTask82`)
- `[Novice +1pt]` 锻造 产出总价值 ≥ 250,000 GP (`SmithingTask88`)
- `[Easy +2pt]` 条件:锻造 Lv.30 (`SmithingTask95`)
- `[Easy +2pt]` 锻造 触发保留 300× 龙岩锭 (`SmithingTask78`)
- `[Easy +2pt]` 锻造 触发保留 400× 符文锭 (`SmithingTask49`)

### 力量（Strength，共 135 任务 / 393 点，Rank 2 需 20 点，Rank 3 需 39 点）

- `[Novice +1pt]` 条件:力量 Lv.10 (`StrengthTask3`)
- `[Novice +1pt]` 击杀 40× 任意敌人（敌人护甲 ≥ 100） [强力] (`StrengthTask130`)
- `[Novice +1pt]` 单次命中伤害 ≥ 670 共 50 次（战斗等级 ≥ 75 的敌人，架势 强力） (`StrengthTask100`)
- `[Novice +1pt]` 单次命中伤害 ≥ 900 共 50 次（战斗等级 ≥ 91 的敌人，架势 强力） (`StrengthTask104`)
- `[Novice +1pt]` 单次命中伤害 ≥ 70 共 50 次（战斗等级 ≥ 1 的敌人，架势 打击） (`StrengthTask75`)
- `[Novice +1pt]` 单次命中伤害 ≥ 210 共 50 次（战斗等级 ≥ 25 的敌人，架势 打击） (`StrengthTask77`)
- `[Novice +1pt]` 单次命中伤害 ≥ 350 共 50 次（战斗等级 ≥ 50 的敌人，架势 打击） (`StrengthTask80`)
- `[Novice +1pt]` 单次命中伤害 ≥ 470 共 50 次（战斗等级 ≥ 75 的敌人，架势 打击） (`StrengthTask83`)
- `[Novice +1pt]` 单次命中伤害 ≥ 630 共 50 次（战斗等级 ≥ 91 的敌人，架势 打击） (`StrengthTask87`)
- `[Novice +1pt]` 单次命中伤害 ≥ 140 共 50 次（战斗等级 ≥ 1 的敌人，架势 强力） (`StrengthTask92`)

### 扒窃（Thieving，共 171 任务 / 529 点，Rank 2 需 26 点，Rank 3 需 53 点）

- `[Novice +1pt]` 条件:ThievingItemGained: 1× 实验之书 (`ThievingTask103`)
- `[Novice +1pt]` 条件:ThievingItemGained: 1× 禁忌魔法书 (`ThievingTask108`)
- `[Novice +1pt]` 条件:ThievingItemGained: 1× 金箭袋 (`ThievingTask119`)
- `[Novice +1pt]` 条件:ThievingItemGained: 1× 珠宝项链 (`ThievingTask125`)
- `[Novice +1pt]` 条件:ThievingItemGained: 1× 平民鞋 (`ThievingTask127`)
- `[Novice +1pt]` 条件:ThievingItemGained: 200× 远古石头碎片 (`ThievingTask134`)
- `[Novice +1pt]` 条件:ThievingItemGained: 10× 宝石碎片 (`ThievingTask137`)
- `[Novice +1pt]` 条件:ThievingItemGained: 1× 兽御师小刀 (`ThievingTask147`)
- `[Novice +1pt]` 条件:扒窃 Lv.10 (`ThievingTask7`)
- `[Novice +1pt]` 条件:ThievingItemGained: 1× 恶棍袖章 (`ThievingTask90`)

### 伐木（Woodcutting，共 113 任务 / 413 点，Rank 2 需 21 点，Rank 3 需 41 点）

- `[Novice +1pt]` 条件:WoodcuttingItemGained: 1× 鸟巢 (`WoodcuttingTask43`)
- `[Novice +1pt]` 条件:WoodcuttingItemGained: 1× 鹰巢 (`WoodcuttingTask46`)
- `[Novice +1pt]` 条件:WoodcuttingItemGained: 1× 龙蜥巢穴 (`WoodcuttingTask49`)
- `[Novice +1pt]` 条件:WoodcuttingItemGained: 1× 橡树种子 (`WoodcuttingTask52`)
- `[Novice +1pt]` 条件:伐木 Lv.10 (`WoodcuttingTask76`)
- `[Novice +1pt]` 条件:WoodcuttingItemGained: 500× 木棒 (`WoodcuttingTask82`)
- `[Novice +1pt]` 伐木 100× 红杉树 (`WoodcuttingTask28`)
- `[Novice +1pt]` 伐木 150× 硬橡树 (`WoodcuttingTask25`)
- `[Novice +1pt]` 伐木 200× 普通树 (`WoodcuttingTask1`)
- `[Novice +1pt]` 伐木 200× 柚树 (`WoodcuttingTask10`)
