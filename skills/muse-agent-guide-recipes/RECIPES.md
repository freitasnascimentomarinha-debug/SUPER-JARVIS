# Muse Agent Guide — Usage Recipes (reference file, NOT a skill)

Source repo: doforu-labs/muse-agent-guide — https://github.com/doforu-labs/muse-agent-guide (branch main, commit 3ec06540e0ae290a68c97cc01f17711772826cad)
Guide that cited it: https://www.theagentnotes.com/2026/10/the-complete-guide-to-muse-skills-from.html
Saved: 2026-12-04. Fetched as plain-text data only via curl from raw.githubusercontent.com (no clone, no scripts run).

What this is: 30+ copy-paste prompt recipes grouped by goal, in English and Chinese. These are plain prompt recipes, NOT SKILL.md files — the repo contains no skills, so nothing here was forced into a skill.
Related files in the same repo (not included here): build-your-own-agent.md, data.md, resources.md, timeline.md, README.md — each also in a .zh-CN.md version.

---

# Uses & recipes — what people actually do with Muse

> **Read this first:** Muse is available in the **US + Canada only (18+)**, so nobody outside those markets — including this repository's maintainer — can open an account and test prompts live. Everything below is therefore **written to documented behaviour**, and each group is tagged with where it comes from: **[official]** (Meta's own examples), **[connector]** (from the small-business connector line), or **[pattern]** (a general agent-use pattern that follows from the design).
>
> 中文版 → [uses.zh-CN.md](uses.zh-CN.md)

---

## The five rules that make any personal agent work

1. **Ask for the outcome, not the steps.** *"Cut my subscription spend by $50/month"* beats *"open settings and cancel Netflix"* — the agent picks the path, and can find better options.
2. **Always ask for the plan before the action.** *"Draft a plan first, don't do anything yet."* Two minutes of review prevents most disasters, and it's how the approval gates are designed to be used.
3. **Name your constraint.** Budget, deadline, tone, "cheapest", "no new accounts". An agent without constraints optimises for the wrong thing.
4. **Use the approval gate as a feature, not a nuisance.** Decide once which actions must always come back to you: sending, paying, connecting a new app.
5. **Teach it once.** It keeps what you tell it — *"I never book before 10am"* pays off for months. This is also exactly what you should think about before sharing personal context (see the privacy section of the [README](README.md)).

---

## 1. Saving money 💸

| Recipe | How to ask | Notes |
|---|---|---|
| **Subscription audit** | "Find every recurring charge you can in my email, total them by month, and list what you'd cancel first — **don't cancel anything yet**." | [pattern] The review step is the point: you approve the list, it executes. |
| **Price-drop watch** | "Watch this item; if it drops below $X, tell me. If it's within 30 days of my purchase and covered, file the price-drop claim." | [official] Link's protections include price-drop refunds, and Muse is the first agent covered by them. |
| **Plan comparison** | "I pay $Y/month for Z. Find cheaper equivalents, list what I'd lose, then stop." | [pattern] Works because it can browse and read real plan pages. |
| **Renewal calendar** | "Build me a list of every renewal in the next 12 months with the date and amount." | [pattern] One-off, saves the annual "what did I forget" panic. |
| **"Cancel this for me"** | "Cancel this subscription. Show me the plan first, and ask me before you confirm." | [pattern] Retention flows are dark patterns; make it ask. |

## 2. Email & messages ✉️

| Recipe | How to ask | Notes |
|---|---|---|
| **Triage with rules** | "Every weekday at 8am: sort unread mail into (a) needs me today, (b) waiting on someone else, (c) FYI. Draft replies for (a), don't send." | [official] "sort your email" is Meta's own headline example. |
| **Follow-up chaser** | "Anything I sent that hasn't been answered in 5 days — draft a polite nudge for each." | [pattern] The "don't send" default keeps you in the loop. |
| **Meeting prep** | "For tomorrow's 10am, give me: who they are, our last three exchanges, and three questions to ask." | [pattern] Reads mail *and* the web. |
| **Unsubscribe sweep** | "List the newsletters I haven't opened this year and unsubscribe from the ones I approve." | [pattern] Good first task — low risk, immediate payoff. |
| **Inbox-zero policy** | "From now on, if I say 'archive this', move it and remember the sender's category." | [pattern] Shows the "it remembers" behaviour. |

## 3. Travel, bookings & food 🍽️

| Recipe | How to ask | Notes |
|---|---|---|
| **Restaurant booking with constraints** | "Book a table for 4 on Friday ~7pm, quiet enough to talk, within 20 minutes' walk, vegetarian options. Show me options first." | [official] "books reservations" is in Meta's own list. |
| **Disruption recovery** | "My flight was cancelled. Find the earliest alternative, tell me the cost difference, then wait for my go-ahead." | [pattern] Book-then-drop in real time is where agents shine. |
| **Trip skeleton** | "Build a 3-day Tokyo plan with one anchor per day, walking distance between stops, and a rain backup." | [pattern] Ask for anchors, not a minute-by-minute schedule. |
| **Recurring order** | "Every second Monday, order the usual coffee beans — ask if the price moved more than 10%." | [pattern] Standing orders are the highest-value automation. |
| **Menu adaptation** | "Take the recipe I saved and rebuild it for a dairy-free guest." | [official] Meta's example: recipe → adjusted dinner menu. |

## 4. Shopping 🛒

| Recipe | How to ask | Notes |
|---|---|---|
| **Constrained comparison** | "Compare these three. Rank by total cost including shipping to my address. Don't order." | [official] "shops for you" is Meta's own example. |
| **Restock radar** | "Tell me when the household items I buy most are running low (based on order history)." | [pattern] |
| **Gift research** | "Find three gifts for a 12-year-old who likes building games, under $40, arriving before the 20th." | [pattern] Constraints do the work. |
| **Return handling** | "Start the return for this order: print or email the label, tell me where to drop it." | [pattern] Boring, and exactly what you want an agent for. |
| **Checkout safety** | "You may pay up to $50 without asking; anything above, ask." | [pattern] Set the threshold once; Link's one-time-use card limits exposure. |

## 5. Calendar, health & home 📅

| Recipe | How to ask | Notes |
|---|---|---|
| **Fitness plan** | "Build a 3-day-a-week plan for the next 6 weeks around my calendar, adapting to what I actually completed." | [official] "builds fitness plans" is in Meta's list. |
| **Calendar defence** | "Protect 2 hours of focus time every morning; move what conflicts, tell me what you moved." | [official] "manages calendars". |
| **Family logistics** | "Collect every school deadline from my email and put one weekly summary on Sunday." | [pattern] |
| **Meal week** | "Turn my saved recipes into a 5-dinner plan + a single shopping list." | [official] |
| **Renewals & maintenance** | "Remind me about the car service every 6 months and rebook the same garage." | [pattern] |

## 6. Small business (the 15+ connector line) 🏢

These follow from the officially listed connectors — Asana, Box, Canva, Dropbox, Figma, Granola, HighLevel, Intuit QuickBooks, Klaviyo, Lovable, Notion, Shopify, Slack, Stripe, Zoom, plus Facebook / Instagram / Meta ads. **[connector]**

| Recipe | How to ask | Notes |
|---|---|---|
| **Weekly revenue recap** | "Every Monday 8am: last week's revenue from Stripe and Shopify, top 5 products, anything down >20% vs the week before. Post it to me here." | Starter metric, not a dashboard. |
| **Invoice chasing** | "Find invoices overdue >7 days in QuickBooks, draft a polite reminder for each, don't send." | Cash flow, zero risk with the draft-only default. |
| **Support triage** | "Summarise unread Slack threads in #support into: needs a human, blocked, closed. Draft answers for the middle group." | |
| **Ad watch** | "If a Meta ad's cost per result rises more than 30% week-over-week, tell me which one and what changed." | Needs ads access; agent reads the numbers so you don't. |
| **Pipeline nudge** | "Anything in HighLevel with no activity for 14 days — draft a re-engagement message." | |
| **Design hand-off** | "Turn the Figma comments from this week into a checklist in Notion." | |

## 7. Research & documents 📚

| Recipe | How to ask | Notes |
|---|---|---|
| **Cited briefing** | "Give me 10 sources on X, each with a one-line reason it's credible, and flag anything you couldn't verify." | [pattern] Ask for the flag — it's the honest-use habit. |
| **Comparison table** | "Compare A vs B across price / lock-in / limits, and mark which cells you're unsure about." | |
| **Document digest** | "Read this 80-page filing, give me 10 bullets and the three numbers that matter." | |
| **First-draft writing** | "Draft a 200-word reply to this thread in my voice — here are three emails I've written before." | Giving samples beats describing your tone. |

---

## Permission setup, in 5 minutes

Do this **before** your first real task:

1. **Decide the always-ask list:** sending, paying, connecting a new app. (Muse's defaults are already conservative — confirm rather than fight them.)
2. **Review per-connection permissions** in settings; disconnect anything you don't want read.
3. **Know the controls that exist:** instant disconnect, audit trail, VM file export, "forget".
4. **Understand the limits:** "forget" does not guarantee the original message disappears, and dossiers are built hourly about you *and the people you mention* (source: [TIME, 2026-10-06](https://time.com/article/2026/10/06/meta-muse-ai-agent-privacy/)). The honest framing: use it for tasks, not for secrets.
5. **Prefer the local equivalent for anything sensitive** — see [`build-your-own-agent.md`](build-your-own-agent.md).

## Things it will get wrong

- **Retention flows.** Cancellations are designed to be hard; always make it show you the plan.
- **Anything time-critical.** It's an agent with a queue, not a real-time system — verify deadlines yourself.
- **Numbers in summaries.** Ask for the source link for any figure you'll act on; treat prose summaries as leads, not facts.
- **Long, unconstrained tasks.** *"Organise my life"* produces mush. One goal, one loop, review, repeat.
- **Your private context.** There is no undo for something an always-on agent already knows — decide what you feed it on purpose.

---

**Contributing a recipe:** open an issue with *the goal, the exact wording you used, and what happened*. Recipes with real outcomes are worth ten theoretical ones.


---

# Versão em chinês / Chinese version (uses.zh-CN.md)

# 用法与配方 —— 人们实际上拿 Muse 做什么

> **先说明:** Muse 目前只对**美国 + 加拿大(18 岁以上)**开放,所以包括本仓库维护者在内,不在这些地区的人**无法开号实测提示词**。因此下面全部是**按官方文档描述的行为写的**,每组都标了来源:**[官方]**(Meta 自己举的例子)、**[连接器]**(来自小企业连接器清单)、**[模式]**(由产品设计推导出的通用 agent 用法)。
>
> English (default) → [uses.md](uses.md)

---

## 让任何个人 agent 都能用起来的五条原则

1. **要结果,不要步骤。** *"帮我把订阅支出每月砍掉 50 美元"* 远好于 *"打开设置取消 Netflix"* —— 路径让它选,它可能找到更好的办法。
2. **动手前先要计划。** *"先给我一份方案,什么都别做。"* 两分钟审阅能避免绝大多数事故,这也正是审批关卡的设计用法。
3. **把约束说清楚。** 预算、期限、语气、"要最便宜的"、"不许开新账号"。没有约束的 agent 会朝着错误的方向优化。
4. **把审批关卡当功能,别当麻烦。** 一次性定好哪些动作必须回到你手上:发送、付款、接入新应用。
5. **教一次,用很久。** 你说过的它会记住 —— *"我从不订早上 10 点之前的"* 能管用好几个月。这也正是你在**投入个人上下文之前**该想清楚的事(见 [README](README.zh-CN.md) 的隐私一节)。

---

## 一、省钱 💸

| 配方 | 怎么说 | 说明 |
|---|---|---|
| **订阅审计** | "在邮件里找出所有周期性扣费,按月汇总总额,并列出你建议先砍的 —— **先别取消任何东西**。" | [模式] 审阅这一步才是关键:你确认清单,它去执行。 |
| **降价盯梢** | "盯着这件商品,低于 X 元告诉我;如果在我购买后 30 天内且符合条件,直接提交降价补差申请。" | [官方] Link 的购买保护含降价补差,而 Muse 是首个被它覆盖的 agent。 |
| **套餐比价** | "我每月为 Z 付 Y 元。找更便宜的等价方案,列出我会损失什么,然后停。" | [模式] 能浏览并读懂真实的套餐页,这是它成立的前提。 |
| **续费日历** | "把未来 12 个月所有续费整理成一张表:日期 + 金额。" | [模式] 一次搞定,省掉每年"我忘了什么"的慌张。 |
| **替我取消** | "帮我取消这个订阅。先给方案,确认前问我。" | [模式] 挽留流程都是暗黑模式,让它必须先问。 |

## 二、邮件与消息 ✉️

| 配方 | 怎么说 | 说明 |
|---|---|---|
| **规则化分诊** | "每个工作日早 8 点:把未读邮件分成(a)今天要处理(b)在等别人(c)仅供参考。给(a)类起草回复,不要发送。" | [官方]"整理邮件"是 Meta 自己打头阵的例子。 |
| **跟进提醒** | "我发出超过 5 天没回复的:各起草一封礼貌催促。" | [模式] "不要发送"的默认值让你始终在环里。 |
| **会前准备** | "明天 10 点那场:对方是谁、我们最近三次往来、三个该问的问题。" | [模式] 同时读邮件和网页。 |
| **退订大扫除** | "列出我今年一次都没打开的订阅邮件,我确认的那些帮我退订。" | [模式] 适合当第一个任务 —— 低风险、见效快。 |
| **收件箱规则** | "以后我说'归档这封',就移走,并记住这个发件人的分类。" | [模式] 演示"它会记住"这件事。 |

## 三、出行、订位与吃 🍽️

| 配方 | 怎么说 | 说明 |
|---|---|---|
| **带约束的订位** | "周五晚 7 点前后订 4 人桌:安静到能聊天、步行 20 分钟内、有素食。先给我选项。" | [官方]"订餐厅"在 Meta 的例子里。 |
| **行程中断恢复** | "我航班取消了。找最早的替代方案,告诉我差价,然后等我点头。" | [模式] 实时改签是 agent 最出彩的场景。 |
| **行程骨架** | "做一份 3 天东京计划,每天一个主锚点,锚点之间步行可达,再给一个下雨备选。" | [模式] 要锚点,不要精确到分钟的日程。 |
| **周期复购** | "每隔一周订一次常喝的那款咖啡豆;价格涨超过 10% 就问我。" | [模式] 固定复购是价值最高的自动化。 |
| **菜谱改造** | "把我收藏的那道菜改造成不含乳制品的版本。" | [官方] Meta 的例子:菜谱 → 调整后的家宴菜单。 |

## 四、购物 🛒

| 配方 | 怎么说 | 说明 |
|---|---|---|
| **带约束的比价** | "比这三件。按含运到我地址的总价排序。不要下单。" | [官方]"帮你购物"在 Meta 的例子里。 |
| **补货雷达** | "根据我历史订单,家里常买的东西快用完时提醒我。" | [模式] |
| **礼物调研** | "给一个喜欢搭积木游戏的 12 岁小孩找三份礼物,40 美元以内,20 号前到。" | [模式] 约束越多,结果越好。 |
| **退货处理** | "把这一单的退货发起掉:寄或邮件面单,告诉我拿去哪儿寄。" | [模式] 很无聊,但这正是你要 agent 干的。 |
| **结账安全线** | "50 美元以内可以直接付,超过就问我。" | [模式] 阈值设一次;Link 的一次性卡限制暴露面。 |

## 五、日程、健康与家庭 📅

| 配方 | 怎么说 | 说明 |
|---|---|---|
| **健身计划** | "围绕我的日历做一份每周 3 次、为期 6 周的计划,并按照我实际完成的进度调整。" | [官方]"定制健身计划"在 Meta 的清单里。 |
| **日历防守** | "每天上午保护 2 小时专注时间;冲突的挪走并告诉我挪了什么。" | [官方]"管理日程"。 |
| **家庭事务** | "从我的邮件里把所有学校截止日期抓出来,每周日给我一份汇总。" | [模式] |
| **一周晚餐** | "把我收藏的菜谱变成 5 顿晚餐计划 + 一张购物清单。" | [官方] |
| **保养提醒** | "每 6 个月提醒我保养车,并续同一家店。" | [模式] |

## 六、小企业(15+ 连接器线) 🏢

以下用法来自官方列出的连接器 —— Asana、Box、Canva、Dropbox、Figma、Granola、HighLevel、Intuit QuickBooks、Klaviyo、Lovable、Notion、Shopify、Slack、Stripe、Zoom,外加 Facebook / Instagram / Meta ads。**[连接器]**

| 配方 | 怎么说 | 说明 |
|---|---|---|
| **每周营收简报** | "每周一 8 点:上周 Stripe 与 Shopify 的营收、Top 5 商品、环比跌超 20% 的项。发到这里给我。" | 起步指标,不是仪表盘。 |
| **催收账款** | "QuickBooks 里逾期 7 天以上的发票,各起草一封礼貌提醒,不要发送。" | 现金流,配合"只起草"默认值零风险。 |
| **客服分诊** | "把 #support 未读的 Slack 串归纳成:需人工、卡住、已闭环。给中间组起草回复。" | |
| **广告盯盘** | "某条 Meta 广告的单次成效成本环比涨超 30% 就告诉我,并说清哪里变了。" | 需要广告权限;它替你看数字。 |
| **商机唤醒** | "HighLevel 里 14 天无活动的,各起草一条唤醒消息。" | |
| **设计交接** | "把本周 Figma 的评论变成 Notion 里的待办清单。" | |

## 七、研究与文档 📚

| 配方 | 怎么说 | 说明 |
|---|---|---|
| **带引用的简报** | "就 X 给我 10 个来源,每个附一句它为什么可信;你无法核实的要标出来。" | [模式] 主动要求"标明不确定",这是诚实使用的习惯。 |
| **对比表** | "在价格 / 锁定风险 / 限制三个维度对比 A 与 B,你不确定的格子要标出来。" | |
| **长文档摘要** | "读这份 80 页文件,给我 10 条要点和三个关键数字。" | |
| **初稿代笔** | "按我的语气写 200 字回复 —— 这是我以前写过的三封邮件。" | 给样本,比描述语气有效得多。 |

---

## 权限设置,五分钟搞定

**在第一个真实任务之前**做:

1. **定下"永远先问"清单:** 发送、付款、接入新应用(Muse 的默认值本来就保守 —— 确认它,而不是对抗它)。
2. **逐项检查每个连接的权限**,不想被读的直接断开。
3. **知道有哪些控制:** 立即断开、审计轨迹、导出 VM 文件、"忘记"。
4. **明白边界:** "忘记"**不保证**原始消息消失;而且它对**你和你提到的人**每小时都在建档(来源:[TIME,2026-10-06](https://time.com/article/2026/10/06/meta-muse-ai-agent-privacy/))。诚实的用法是:**拿它办杂事,别拿它存秘密**。
5. **敏感的事优先用本地自建** —— 见 [`build-your-own-agent.zh-CN.md`](build-your-own-agent.zh-CN.md)。

## 它会做错的事

- **挽留流程。** 取消订阅被设计成很难;务必让它先给你方案。
- **任何时间紧迫的事。** 它是带队列的 agent,不是实时系统 —— 关键截止时间自己核。
- **摘要里的数字。** 任何你要据以行动的数值,都要它给来源链接;把叙述性摘要当线索,不当事实。
- **太长、无约束的任务。** *"帮我整理人生"* 只会得到一坨糨糊。一个目标、一个闭环、审阅、重复。
- **你的私密上下文。** 常驻 agent 已经知道的事没有撤销键 —— 喂它什么,要你有意识地决定。

---

**贡献配方:** 开 Issue,写清**目标、你用的原话、发生了什么**。有真实结果的配方,抵得过十条空想的。
