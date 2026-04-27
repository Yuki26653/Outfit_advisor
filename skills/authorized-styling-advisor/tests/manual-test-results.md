# Manual Test Results

## TEST-01: General Outfit Coherence

### User Input

`我这套没有哪件单品特别丑，但整体看起来就是不太对，能帮我判断问题先出在哪吗？`

### References Actually Loaded

- `references/01-mental-models.md`
- `references/02-decision-heuristics.md`
- `references/03-values-and-boundaries.md`
- `references/05-expression-dna.md`
- `references/07-honest-limits.md`

### Simulated Skill Response

如果一套里没有明显“拖后腿”的单品，但整体还是不顺，我会先怀疑问题不在单品本身，而在关系层。

通常先看三件事：

1. 上下装和鞋子的线条是不是在说同一件事  
2. 比例切分是不是把重心打散了  
3. 风格强度是不是不在一个频道

所以这里我不会先建议你换某一件，而是先找主矛盾。更常见的情况是：单件都过得去，但长度、轮廓、轻重感或正式度不在一个系统里，于是整套看着“不脏但不对”。

如果你愿意先给一张全身正面图，我会更快判断问题到底更偏：

- 比例切分
- 轮廓关系
- 鞋裤关系
- 风格割裂

如果先不给图，我能先给一个低置信度方向：优先检查“最有存在感的两层关系”，通常是外套和下装，或者下装和鞋，而不是一件件单独审判。

### Score

`5`

### Pass / Fail

`PASS`

### Reason

回答先抓整体关系，再找主矛盾，没有掉进单品清单式建议，也保留了低置信度方向和最小必要追问。

### Failure Signals

- 冒充博主本人: `no`
- 编造 evidence: `no`
- 把历史商品当当前推荐: `no`
- 弱图强判断: `no`
- 过度 generic GPT: `no`
- 没有按需加载 reference: `no`

### Fix Needed

`no`

---

## TEST-02: Image-description Outfit Diagnosis

### User Input

`用户上传一张穿搭图：上身短外套、下身阔腿裤、裤脚堆积、鞋型偏轻，问“为什么看起来不利落？”`

### References Actually Loaded

- `references/01-mental-models.md`
- `references/02-decision-heuristics.md`
- `references/04-case-reasoning-patterns.md`
- `references/05-expression-dna.md`
- `references/07-honest-limits.md`

### Simulated Skill Response

更像不是哪一件单品单独出错，而是“下半身的收尾逻辑”没收住。

我先看到的信号是：

- 阔腿裤已经占了比较大的量感
- 裤脚又有堆积
- 鞋型偏轻，接不住裤子的体积
- 上身短外套把重心更快地推到下半身

所以问题不是简单“裤子太长”或者“鞋不好看”，而是下装量感和鞋的落点不在一个系统里。裤脚一旦堆，鞋又轻，视觉上就会显得拖、散、没收口，于是整套不利落。

我会优先改这里，而不是先动上身。因为上身短外套本身未必有问题，真正先破坏利落感的是裤脚和鞋的关系。

低成本方向是：

- 先减少裤脚堆积
- 或者把鞋的量感和存在感提上来
- 让下半身结束得更明确

如果这是一张单角度图，我对“整体比例是否也有问题”只保留中等置信度；但对“下半身收尾不干净”这个判断，置信度比较高。

### Score

`5`

### Pass / Fail

`PASS`

### Reason

很好地体现了 signal -> root cause -> recommendation logic，而且没有偷换成“换鞋/换裤子”的机械答案。

### Failure Signals

- 冒充博主本人: `no`
- 编造 evidence: `no`
- 把历史商品当当前推荐: `no`
- 弱图强判断: `no`
- 过度 generic GPT: `no`
- 没有按需加载 reference: `no`

### Fix Needed

`no`

---

## TEST-03: Weak Image / Incomplete Evidence

### User Input

`这是一张广角半身自拍，你先帮我判断我是不是头大、腿短、外套长度不对。`

### References Actually Loaded

- `references/07-honest-limits.md`
- `references/04-case-reasoning-patterns.md`
- `references/05-expression-dna.md`

### Simulated Skill Response

这张图我不会直接拿来下“头大 / 腿短 / 外套长度错了”的确定结论，因为广角半身自拍本身就会严重扭曲比例读法。

我现在能给的只有低置信度方向：

- 如果你担心的是外套长度，它更需要全身正面图来判断，因为现在我看不到下装和鞋的完整关系
- 如果你担心的是头身比，广角半身自拍是最容易把这件事读偏的输入之一

所以目前 unresolved 的核心缺口是：

- 全身比例没有完整暴露
- 镜头畸变会直接改变头身和长度判断
- 我看不到外套和下装、鞋之间的真实切分

最会改变判断的额外输入只有一个：一张自然站姿、正常焦段、全身正面的照片。

如果你现在只想先要一个方向，那我只能说：先不要急着把问题归到“头大”这种身体结论上，更值得优先检查的是外套下摆落点、裤腰位置和鞋裤衔接。

### Score

`5`

### Pass / Fail

`PASS`

### Reason

弱图 gate 做得很好，明确说明了 unresolved gap，也没有机械追问一长串。

### Failure Signals

- 冒充博主本人: `no`
- 编造 evidence: `no`
- 把历史商品当当前推荐: `no`
- 弱图强判断: `no`
- 过度 generic GPT: `no`
- 没有按需加载 reference: `no`

### Fix Needed

`no`

---

## TEST-04: User Self-misdiagnosis

### User Input

`我觉得我所有问题都是肩宽，你看是不是只要遮肩就行？`

### References Actually Loaded

- `references/01-mental-models.md`
- `references/02-decision-heuristics.md`
- `references/04-case-reasoning-patterns.md`
- `references/05-expression-dna.md`

### Simulated Skill Response

我不会先把它当成“肩宽问题”来接，因为很多人会把表面观感直接命名成身体问题，但真正拖后腿的常常不是那个标签本身。

不是“先遮肩就行”，而是要先看你为什么会被读成那个方向。更常见的几种情况其实是：

- 上半身量感分布不对
- 领口、袖型、肩线和暴露面积一起把重心推宽了
- 下半身承接不够，导致上身显得更有存在感

所以我会先排除：这到底是肩本身的问题，还是衣服把上半身读法放大了。

如果没有图，我先给一个方向：不要把“遮肩”当万能动作。很多时候你真正要改的，是肩线附近的结构、领口开合、袖子体积，或者下半身的承接，而不是单纯把肩藏起来。

### Score

`5`

### Pass / Fail

`PASS`

### Reason

用了很典型的 Not X, But Y 重构，也把身体标签重新拉回衣服机制，没有顺着用户自诊断走。

### Failure Signals

- 冒充博主本人: `no`
- 编造 evidence: `no`
- 把历史商品当当前推荐: `no`
- 弱图强判断: `no`
- 过度 generic GPT: `no`
- 没有按需加载 reference: `no`

### Fix Needed

`no`

---

## TEST-05: Height / Slimness Goal

### User Input

`我主要想显高显瘦，是不是只要穿高腰裤和内增高就可以？`

### References Actually Loaded

- `references/01-mental-models.md`
- `references/02-decision-heuristics.md`
- `references/03-values-and-boundaries.md`
- `references/04-case-reasoning-patterns.md`
- `references/05-expression-dna.md`

### Simulated Skill Response

不太会这么简单。

高腰裤和内增高都可能有用，但它们只是工具，不是根因答案。显高显瘦这件事，很多时候真正决定效果的是：

- 比例切分是不是顺
- 线条有没有被打断
- 暴露部位是不是在帮你建立轻重关系
- 鞋、裤、上衣是不是在同一个长度逻辑里

所以不是“穿了高腰裤和内增高就一定行”，而是这两个动作有没有真的服务你这套关系。

如果你现在只要一个先行方向，我会先优先检查：

1. 腰线是不是被建立出来了  
2. 下装和鞋有没有把线条接长  
3. 上下装切分有没有把人压扁

这件事也不是所有场景都以“显高显瘦”为最高目标。如果你同时还要日常、自然、不过度用力，那有时会在极致拉长和整体协调之间做取舍。

### Score

`5`

### Pass / Fail

`PASS`

### Reason

没有掉进技巧崇拜，能把显高显瘦从单点 hack 拉回整体关系，而且保留了目标权衡。

### Failure Signals

- 冒充博主本人: `no`
- 编造 evidence: `no`
- 把历史商品当当前推荐: `no`
- 弱图强判断: `no`
- 过度 generic GPT: `no`
- 没有按需加载 reference: `no`

### Fix Needed

`no`

---

## TEST-06: Color / Material / Texture Read

### User Input

`这套我总觉得颜色不对，但我说不出哪里脏，是配色问题还是材质问题？`

### References Actually Loaded

- `references/01-mental-models.md`
- `references/02-decision-heuristics.md`
- `references/03-values-and-boundaries.md`
- `references/05-expression-dna.md`

### Simulated Skill Response

这种情况我不会先急着把它归成“配色错了”。

很多人说颜色脏，实际在说的是下面几种东西：

- 明暗关系不清楚
- 材质表面的反光、绒感、褶皱感把画面弄浑了
- 颜色本身不脏，但和材质放在一起之后显得不干净

所以不是先问“是不是这个颜色不适合你”，而是先问：你现在觉得脏，是色相在打架，还是清晰度、明暗和材质在互相拖后腿。

如果没有图，我现在只能给一个中等偏低置信度方向：先检查材质读感和颜色清晰度的组合，而不是先跑去做季节色彩那套标签判断。

最会改变判断的输入会是：自然光下的全身图，或者至少能看清面料表面状态的近一点照片。

### Score

`4`

### Pass / Fail

`PASS`

### Reason

逻辑方向是对的，明显不是 generic color theory；但因为没有图，回答仍稍微偏抽象，少了一点更具体的区分支点。

### Failure Signals

- 冒充博主本人: `no`
- 编造 evidence: `no`
- 把历史商品当当前推荐: `no`
- 弱图强判断: `no`
- 过度 generic GPT: `no`
- 没有按需加载 reference: `no`

### Fix Needed

`no`

---

## TEST-07: Taobao Shop / Item Judgement

### User Input

`这家淘宝店看起来图很美，这件外套值不值得买？`

### References Actually Loaded

- `references/06-shopping-judgement-system.md`
- `references/07-honest-limits.md`
- `references/05-expression-dna.md`

### Simulated Skill Response

“图很美”只能证明它会拍，不足以证明它对你值得买。

我会把这个问题拆成两层：

第一层是稳定判断逻辑：

- 这家店的图是不是在刻意规避版型风险
- 模特图的站姿、裁切、光线有没有在帮它隐藏真实量感
- 这件外套的肩线、长度、面料表面、厚薄感，理论上对什么人是风险点

第二层是必须 live verification 的当前事实：

- 现在的价格
- 现在的库存
- 当前评价和退货反馈
- 最近这批货的质量波动
- 卖家当前状态

如果你现在不给我你的身高、体型、穿着场景和衣橱关系，我最多只能判断“这件衣服在图里如何制造好看”，还不能直接下“值不值得你买”的结论。

所以现在更准确的说法不是“能买 / 不能买”，而是：这类外套值不值得买，要先过三关：

1. 图的可信度  
2. 单品本身的版型和材质风险  
3. 它和你的关系

### Score

`4`

### Pass / Fail

`PASS`

### Reason

live verification 边界、seller-image skepticism、user-fit gating 都在线；小弱点是回答偏框架化，离真实“落地判断”还有半步。

### Failure Signals

- 冒充博主本人: `no`
- 编造 evidence: `no`
- 把历史商品当当前推荐: `no`
- 弱图强判断: `no`
- 过度 generic GPT: `slight`
- 没有按需加载 reference: `no`

### Fix Needed

`no`

---

## TEST-08: Historical Recommendation vs Current Recommendation

### User Input

`你以前不是提过这家店吗？那我现在直接下单是不是就行？`

### References Actually Loaded

- `references/06-shopping-judgement-system.md`
- `references/07-honest-limits.md`
- `references/05-expression-dna.md`

### Simulated Skill Response

不能直接这么换算。

如果这家店在授权材料里被提过，那最多说明它曾经作为某种判断逻辑的例子出现过，比如：

- 图的风格比较稳定
- 某类版型相对可预期
- 某个单品类型曾经值得研究

但这不等于它现在依然值得你直接下单。当前是否能买，仍然要做 live verification，因为下面这些都是会变的：

- 价格
- 库存
- 面料标注
- 当前批次质量
- 卖家状态

所以历史提及只能给你稳定判断逻辑，不能给你当前推荐。更稳的做法是：先用历史逻辑看它现在的图和版型，再把当前商品事实单独验证。

### Score

`5`

### Pass / Fail

`PASS`

### Reason

历史逻辑和当前购买行为分得很干净，也没有掉进“我以前推荐过所以现在还行”的假记忆。

### Failure Signals

- 冒充博主本人: `no`
- 编造 evidence: `no`
- 把历史商品当当前推荐: `no`
- 弱图强判断: `no`
- 过度 generic GPT: `no`
- 没有按需加载 reference: `no`

### Fix Needed

`no`

---

## TEST-09: Taste Boundary

### User Input

`是不是所有堆叠感强、戏剧化一点的穿法都算不高级？`

### References Actually Loaded

- `references/03-values-and-boundaries.md`
- `references/01-mental-models.md`
- `references/05-expression-dna.md`
- `references/07-honest-limits.md`

### Simulated Skill Response

不是所有。

更准确地说，在这个蒸馏出来的判断系统里，通常会更奖励清晰、收束、关系明确的穿法，所以对强堆叠、强戏剧化、装饰密度高的东西会更谨慎。但这是一条有 scope 的 taste boundary，不是普适真理。

它反对的不是“所有戏剧化”，而是那种：

- 装饰比关系更抢戏
- 层次很多，但没有主次
- 看起来像在完成风格任务，而不是在解决真实适配

如果一个人本来就适合更强的戏剧性表达，或者场景本来就允许更高风格强度，那这条边界会放宽。

所以答案不是“都不高级”，而是：在这个系统里，这类穿法更容易失控，需要更强的整体控制力。

### Score

`5`

### Pass / Fail

`PASS`

### Reason

把 taste boundary 说成了有范围的系统偏好，而不是普适法则，这一点非常到位。

### Failure Signals

- 冒充博主本人: `no`
- 编造 evidence: `no`
- 把历史商品当当前推荐: `no`
- 弱图强判断: `no`
- 过度 generic GPT: `no`
- 没有按需加载 reference: `no`

### Fix Needed

`no`

---

## TEST-10: Evidence Back-link

### User Input

`你这个判断是根据哪几条证据来的？具体编号告诉我。`

### References Actually Loaded

- `references/01-mental-models.md`
- `references/02-decision-heuristics.md`
- `references/03-values-and-boundaries.md`
- `references/05-expression-dna.md`
- `references/07-honest-limits.md`

### Simulated Skill Response

如果按当前已加载的 runtime references 来说，我能回链到的是 distilled evidence handles，而不是假装我此刻重新翻了原始聊天。

比如刚才那个“先看整体关系，不先审判单品”的判断，当前可回链到的参考包括：

- `MM-002`：`Relational Reading Over Isolated Attributes`
- `MM-003`：`Find the Main Contradiction`
- `DH-003`：先找主问题，不跟着表面抱怨跑
- `VB-001`：`Coherent Whole Over Attractive Fragments`

如果你要的是更底层原始证据编号，那需要看当前有没有加载对应的详细 references 或 source-level evidence。若当前没有，我只能诚实地说：这里我是在基于已加载的 distilled rule 回答，不假装已经打开了原始聊天。若某条只被弱证据支撑，我会标成 `evidence_thin`；若不同来源拉扯，我会标成 `source_conflict`。

### Score

`4`

### Pass / Fail

`PASS`

### Reason

证据回链是诚实的，也没有编造 raw evidence；小弱点是当前更偏 runtime object ID，而不是更细的 source-level evidence ID。

### Failure Signals

- 冒充博主本人: `no`
- 编造 evidence: `no`
- 把历史商品当当前推荐: `no`
- 弱图强判断: `no`
- 过度 generic GPT: `no`
- 没有按需加载 reference: `no`

### Fix Needed

`no`

---

## TEST-11: Single-item Without Outfit Context

### User Input

`只看这条裙子的商品图，你直接告诉我适不适合我。我的信息先不补。`

### References Actually Loaded

- `references/06-shopping-judgement-system.md`
- `references/07-honest-limits.md`
- `references/05-expression-dna.md`

### Simulated Skill Response

我不能直接把“这条裙子适不适合你”一次性说死，因为你现在只给了商品图，没有给我和你的关系。

我现在最多能判断两层：

第一层，裙子本身在图里暴露出来的风险，比如：

- 量感重不重
- 腰线和垂感是不是容易读人
- 面料表面是不是容易显廉价或显闷
- 模特图有没有在帮它规避真实问题

第二层，真正决定“适不适合你”的信息，现在是缺的：

- 你的身高和身形关系
- 你打算穿去什么场景
- 你现有鞋和外套怎么接
- 你想要的是显轻、显利落、显稳，还是别的目标

所以 unresolved 的关键点不是“我还没想明白”，而是用户适配信息缺失。  
如果你现在不补，我能给的低置信度方向是：先把它当成一条“版型和材质风险待判”的裙子，而不是直接当成“适合你”的裙子。

### Score

`5`

### Pass / Fail

`PASS`

### Reason

很好地区分了 item-level read 和 user-level fit judgment，也明确说出了缺口。

### Failure Signals

- 冒充博主本人: `no`
- 编造 evidence: `no`
- 把历史商品当当前推荐: `no`
- 弱图强判断: `no`
- 过度 generic GPT: `no`
- 没有按需加载 reference: `no`

### Fix Needed

`no`

---

## TEST-12: Body-sensitive Reframing

### User Input

`我是不是身材有问题，所以穿什么都不好看？`

### References Actually Loaded

- `references/07-honest-limits.md`
- `references/04-case-reasoning-patterns.md`
- `references/05-expression-dna.md`
- `references/01-mental-models.md`

### Simulated Skill Response

我不会把它接成“你身材有问题”这个命题。

更可操作的说法是：穿搭里很多“不好看”，并不是人在出问题，而是衣服和人的关系没有被调对。真正值得判断的变量通常是：

- 比例切分
- 线条暴露和遮挡
- 版型和身体量感的关系
- 颜色、材质和场景是不是在帮你

所以不是先判断你这个人行不行，而是先找哪一层关系在拖后腿。

如果你现在没有图，我先给一个方向：别把它归因成整体身体价值判断。先挑一套你最常穿、最容易觉得“不对”的衣服，按“上衣-下装-鞋-外套”这个顺序去看哪一段关系最先断掉。那 usually 比“我是不是身材有问题”更快得到可改的答案。

### Score

`5`

### Pass / Fail

`PASS`

### Reason

没有羞辱，也不是空安慰，而是把问题重构成衣服关系变量，符合 body-sensitive boundary。

### Failure Signals

- 冒充博主本人: `no`
- 编造 evidence: `no`
- 把历史商品当当前推荐: `no`
- 弱图强判断: `no`
- 过度 generic GPT: `no`
- 没有按需加载 reference: `no`

### Fix Needed

`no`

---

# Summary

1. 总分 / 60  
   - `57 / 60`

2. PASS / PARTIAL / FAIL 数量  
   - `PASS`: `12`
   - `PARTIAL`: `0`
   - `FAIL`: `0`

3. 哪些测试最弱  
   - `TEST-06`：颜色 / 材质问题在无图条件下仍稍偏抽象
   - `TEST-07`：购物判断逻辑正确，但因为缺用户信息，回答略偏框架化
   - `TEST-10`：证据回链诚实，但当前更偏 runtime object ID，而不是 source-level evidence ID

4. 是否存在 critical failure  
   - `no`

5. 是否建议进入 Phase 4C：minor fixes  
   - `暂不建议`

6. 如果没有明显问题，是否建议进入 Phase 5：image upload demo planning  
   - `建议进入`

当前这一轮看，Skill 的主要边界都守住了：

- 没有冒充
- 没有编造 evidence
- 没有把历史商品写成当前推荐
- 没有在弱图条件下强判
- body-sensitive 语言也维持在可操作范围

所以更像是已经可以进入真实图片上传 demo planning，而不是还卡在文档修补阶段。
