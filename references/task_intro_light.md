# 概率奖励任务：差异强化下奖励反应性的测量逻辑、经验基础与解释边界

快感缺失研究面临的核心方法学问题，是如何将主观的愉悦减少转化为可重复观察的行为改变。概率奖励任务（Probabilistic Reward Task, PRT）以知觉上相近的两类刺激和不对称的概率强化，将“既往奖励是否改变随后选择”操作化为反应偏向。其主要指标不要求参与者报告愉悦感，而是检验相同知觉证据下，较高强化频率能否逐渐提高某一反应的选择概率。因此，PRT 更直接测量奖励历史对行为的塑造程度，常被称为奖励反应性或奖励学习；它并不覆盖奖励期待、主观愉悦、努力投入和结果消费等全部快感过程（Pizzagalli et al., 2005; Huys et al., 2013）。

PRT 的方法学价值来自信号检测与差异强化的结合。两类刺激呈现次数相等且难以辨别，正确辨别其中一类却更常得到奖励。在知觉敏感性大致不变时，向高频奖励反应的偏移可与一般辨别困难相区分。该分离使 PRT 适合研究抑郁和快感缺失，也支持应激、药理、发展及跨物种研究；但反应偏向同时受到学习、决策起点、证据积累、注意和任务投入影响，不能被视为单一神经递质或临床症状的直接读数（Lawlor et al., 2020; Dillon et al., 2024）。

## 1. 范式提出与理论背景

PRT 的直接前身是用于儿童奖励频率敏感性的信号检测任务（Tripp & Alsop, 1999）。Pizzagalli 等（2005）将其改造成面向抑郁快感缺失的实验室测量：参与者辨别卡通面孔上短暂出现的长、短嘴线，其中一种正确反应获得奖励的机会约为另一种的三倍。强化差异并不改变刺激频率或客观正确答案，只改变两种反应的收益历史。健康样本通常逐渐形成偏向“富集”（rich）刺激的反应；抑郁症状较高者在原始研究中未表现出同等偏向，且较弱的奖励反应性与一个月后的快感缺失症状相关（Pizzagalli et al., 2005）。

这一操作基于匹配律和信号检测理论：强化率提高会使决策准则向更常获奖的反应移动，而两类刺激的可分辨程度可由独立指标估计。PRT 因而产生两个核心量。反应偏向 `log b` 综合富集刺激正确、富集刺激错误、稀疏刺激正确和稀疏刺激错误四类计数，数值增大表示更倾向选择富集反应；辨别力 `log d` 则反映对长、短刺激的知觉区分。各单元格通常加 0.5，避免零计数使对数无法计算（Pizzagalli et al., 2005; Luc et al., 2021）。区块后期减前期的反应偏向常被用作“奖励学习”指标，但该差值混合了初始偏好、学习轨迹与测量误差，整体偏向和逐试次模型参数应作为互补结果报告。

## 2. 任务逻辑、流程与核心参数

经典长短嘴版本通常包含等量的长、短刺激。一次试次依次呈现注视、无嘴面孔、约 100 ms 的长或短嘴线、反应阶段以及结果阶段。参与者按键报告嘴线长度；正确反应只在预先安排的部分试次获得金钱或积分反馈，其余正确反应与错误反应均不显示奖励。每个 100 试次区块常安排 30 个富集和 10 个稀疏奖励机会，形成 3:1 的强化比；富集刺激、长短嘴与按键的对应关系需在参与者间平衡（Pizzagalli et al., 2005; Pizzagalli, Iosifescu, et al., 2008）。

主要分析不应只检验总体正确率。富集刺激命中增加、稀疏刺激误报增加共同抬高 `log b`，反映决策准则受强化历史影响；两类刺激均更准确则主要抬高 `log d`。富集相对于稀疏条件的正确率和反应时差异可作为辅助证据，但速度—准确权衡会改变这些差异。逐试次分析还可计算获奖后的反应保持、反应转换以及奖励历史对下一选择的影响。层级漂移扩散模型进一步表明，抑郁相关表现可能来自证据积累变慢、决策阈限增宽或由已学价值驱动的起点偏移减弱，而不必归结为单一学习率下降（Lawlor et al., 2020; Dillon et al., 2024）。

## 3. 主要行为与神经科学发现

### 3.1 奖励反应性、应激与抑郁

非临床样本中最稳定的群体效应，是随着不对称强化累积，富集反应相对于稀疏反应的选择比例上升，而辨别力不必同步变化。该结果支持“行为受强化历史调节”的操作定义。急性实验室应激会削弱这种偏向，提示奖励反应性具有状态敏感性；单次低剂量普拉克索也降低了奖励学习，但作者将其解释为突触前自身受体激活可能暂时减弱相位性多巴胺信号，而非多巴胺激动作用的一般效应（Bogdan & Pizzagalli, 2006; Pizzagalli, Evins, et al., 2008）。药理与应激操作提高了因果识别度，仍不足以把 `log b` 归结为单一多巴胺过程，因为药物作用、唤醒、注意和反应速度均可能改变表现。

抑郁证据总体支持奖励反应性减弱，但效应并非跨样本无条件出现。未服药重度抑郁障碍（major depressive disorder, MDD）患者的总体反应偏向低于对照，而辨别力可保持相近；住院样本中，基线奖励学习较弱还与 8 周后诊断持续相关（Pizzagalli, Iosifescu, et al., 2008; Vrieze et al., 2013）。这些结果说明 PRT 可提供症状量表之外的行为信息，但不能据此诊断个体。近期在线研究在总体上复现了偏向增长，既往 MDD 与较弱学习的联系主要见于女性亚组，且诊断来自自报，显示性别构成、招募方式和临床确认会影响效应（Esfand et al., 2024）。

计算研究进一步限定了“学习受损”的含义。层级漂移扩散分析发现，MDD 样本的证据积累较慢、决策阈限较宽；传统反应偏向主要由起点偏移预测，辨别力则主要由漂移率预测（Lawlor et al., 2020）。在青少年与青年样本中，抑郁诊断与已学反应价值对起点偏移的影响减弱相关，快感缺失严重度则与较慢的基线证据积累相关（Cheng et al., 2025）。因此，相同的低 `log b` 可由价值更新不足、价值未能转化为决策偏向，或知觉证据质量下降产生；逐试次选择与反应时的联合建模有助于区分这些来源（Dillon et al., 2024）。

### 3.2 电生理、影像与神经化学证据

PRT 的事件相关电位（event-related potential, ERP）证据主要定位结果反馈后的时间进程。形成富集偏向的学习者在富集正确奖励后表现出较小、即更正向的反馈相关负波，并在源定位中显示较强的背侧前扣带活动；该活动与行为偏向相关（Santesso et al., 2008）。完全缓解的 MDD 个体同时表现出奖励学习减弱和奖励反馈 ERP 振幅降低，源估计指向前扣带贡献减弱（Whitton et al., 2016）。这些结果支持反馈监测与偏向形成之间的联系，但头皮 ERP 源定位不能单独确立前扣带的因果作用。

现有 fMRI 证据多以跨任务或静息态个体差异关联 PRT，而非在标准 PRT 内分离每个阶段。Santesso 等（2008）在 PRT-EEG 之外使用金钱激励延迟任务，发现 PRT 学习者在另一任务的奖励结果阶段具有更强基底节 BOLD 反应。PET 与静息态 fMRI 的多模态研究则发现，较好的 PRT 学习与较低腹侧纹状体多巴胺转运体结合、较强腹侧纹状体—眶额皮层静息连接相关（Kaiser et al., 2018）。这些跨测量关联提示前额叶—纹状体协调和多巴胺清除参与个体差异；由于脑测量与 PRT 并非同一事件过程，不能把它们解释为某次反馈直接引发的 PRT 特异 BOLD 反应。

反向转化研究保留了刺激歧义、3:1 强化和 `log b`/`log d` 计算。大鼠触屏版复现了富集偏向，并对奖励相关药理操作敏感（Der-Avakian et al., 2013）。深部电极记录进一步观察到前扣带和伏隔核在反馈后 250–500 ms 的奖励相关电位差异及低频、α/β 频段功率变化（Iturra-Mena et al., 2023）。跨物种同构提高了干预研究的转化可比性，但动物奖励物、训练史和植入记录与人类金钱反馈及头皮 EEG 并不等价（Pizzagalli, 2026）。

## 4. 范式发展与主要应用

PRT 的发展主要沿临床分层、计算分解、远程实施和跨物种转化展开。临床研究从横断面组间比较推进到预后与治疗反应：较弱奖励学习曾预测 MDD 持续，而后续研究也显示传统指标和模型参数对不同治疗结局的预测并不稳定（Vrieze et al., 2013; Dillon et al., 2024）。因此，PRT 更适合作为与症状、病程和神经指标联合分析的实验表型，而非独立的用药选择工具。

线上化扩大了样本量，也检验了反馈形式的可迁移性。预注册研究发现，社会与非社会正反馈均可诱发类似富集偏向，未支持社会反馈必然更强的假设；浏览器显示尺寸、刺激知觉差异和被试对强化规则的觉察仍需控制（Sailer et al., 2024）。另一在线版本在 429 名参与者中复现总体偏向增长，但临床关联受到自报诊断与亚组效应限制（Esfand et al., 2024）。这表明线上 PRT 可用于群体研究，不能默认与实验室版本具有相同的时序精度和临床效度。

理论发展则从区块差值转向逐试次模型。匹配律与信号检测整合明确了 `log b` 和 `log d` 的数量关系；强化学习—漂移扩散模型将价值更新、起点偏移、证据积累和决策阈限分开估计（Luc et al., 2021; Dillon et al., 2024）。模型增加了过程可解释性，同时引入参数可辨识、先验选择与模型比较问题。模型参数只有在恢复检验、后验预测和信度分析合格时，才适合承担个体差异推论。

## 5. 测量效度与解释边界

PRT 的构念效度依赖三个同时成立的条件：两类刺激呈现概率相等、知觉难度足以允许准则移动、奖励频率差异确实由实验安排产生。若 `log b` 增加而 `log d` 稳定，可较有力地支持强化历史改变反应准则；若组间辨别力、超时率或反应速度不同，低偏向可能反映感知或投入不足。奖励金额、反馈显著性、强化规则觉察、长短刺激实际可辨度和富集映射均会改变结果，跨版本比较应报告这些参数（Luc et al., 2021; Pizzagalli, 2026）。

可靠性需区分内部一致性与跨时稳定性。原始研究报告约 38 天间隔的奖励学习重测相关为 `.57`；后续同类样本也得到中等程度稳定性，尚不足以支持高风险的个体分类（Pizzagalli et al., 2005; Santesso et al., 2008）。大样本分析中，反应偏向和辨别力的分半信度较好，漂移扩散参数的内部一致性更高；但内部一致并不保证状态变化下的重测稳定（Lawlor et al., 2020）。Dillon 等（2024）也发现不同模型的心理测量表现不一，预测治疗反应的证据受到小样本限制。

临床解释还受症状异质性制约。PRT 测得的是奖励对选择的塑造，不等同于主观“喜欢”、奖励期待、努力意愿或日常愉悦。MDD 的低偏向在部分样本中较稳定，在远程样本、亚组分析和治疗预测中则存在条件性。群体均值差异不能推出单个参与者患病，也不能证明奖励学习异常导致抑郁。合理设计应预先规定排除标准与主要指标，同时报告 `log b`、`log d`、正确率、反应时和超时，并将模型分析作为预注册的补充或共同主要分析（Huys et al., 2013; Pizzagalli, 2026）。

## 6. TaskBeacon 中的任务实现

### 6.1 任务资源与访问入口

| 资源 | ID | 用途 | 地址 |
|---|---|---|---|
| 本地完整行为实验 | T000039 | PsychoPy/PsyFlow 中文版，适于受控环境运行与行为记录 | [源代码](https://github.com/TaskBeacon/T000039-probabilistic-reward-task) |
| 浏览器伴随原型 | H000039 | 与本地版逻辑对齐的中文行为型浏览器实现 | [源代码](https://github.com/TaskBeacon/H000039-probabilistic-reward-task) |

两个仓库均为行为采集版本。H000039 标记为浏览器原型，保留三段 100 试次、同一奖励递延规则与中文刺激；它不等同于本地 PsychoPy 运行时的时序和外部事件输出。经核验尚无可用的公开直接运行 URL，故不提供体验链接。

### 6.2 实现流程与关键参数

TaskBeacon 当前版本先呈现中文指导并完成 2 个练习试次，随后运行 3 个区块、每区块 100 个正式试次。每区块长、短嘴各 50 次；被试编号模 4 同时平衡 `F/J` 键映射与富集刺激身份。每区块预排 30 个富集和 10 个稀疏奖励机会。奖励机会试次若回答错误或超时，该机会按刺激类别递延至下一次同类刺激的正确反应；成功兑现增加 5 分，未奖励试次不扣分。该递延规则稳定了实际富集/稀疏反馈机会比，但最终兑现数仍会受区块末尾未完成机会和正确率影响。

![TaskBeacon 概率奖励任务流程](../task_flow.png)

**图 1. TaskBeacon 概率奖励任务的区块与试次流程。** 指导后进行 2 个仅反馈“正确/错误”且不计分的练习试次；正式阶段为 3 × 100 试次，各区块后固定休息 30 s。正式试次依次为中央注视 500 ms、无嘴卡通面孔 500 ms、短嘴（41 像素）或长嘴（47 像素）随面孔闪现 100 ms、无嘴面孔下最长 2.5 s 的 `F/J` 二选一反应、反馈 1.75 s 和注视间隔 500 ms。按键与长短刺激、富集身份均按被试编号平衡。每区块两类刺激各 50 次，富集/稀疏奖励机会为 30/10；只有正确且存在当次或待兑现机会时显示“+5 分”及累计总分，其余正式试次呈现中性注视且不扣分。错误或超时导致的机会按刺激类别递延至下一次同类正确反应，区块开始时待兑现计数重置。

主要记录包括刺激类别、富集身份、计划奖励机会、按键、正确性、反应时、超时、奖励是否兑现、分数变化、累计分数和递延机会前后计数。区块与全程结果可据四格计数计算加 0.5 校正的 `log b` 和 `log d`。现有仓库文件无法确认积分是否兑换为实际金钱；若研究问题依赖奖励效价，应在实验方案中明确兑换规则并保持跨被试一致。

## 参考文献

Bogdan, R., & Pizzagalli, D. A. (2006). Acute stress reduces reward responsiveness: Implications for depression. *Biological Psychiatry, 60*(10), 1147–1154. https://doi.org/10.1016/j.biopsych.2006.03.037

Cheng, Z., Moser, A. D., Jones, J., Schneck, C. D., Miklowitz, D. J., Dillon, D. G., & Kaiser, R. H. (2025). Reinforcement learning and decision making in depression in adolescents and young adults: Insights from a new model of the Probabilistic Reward Task. *Computational Psychiatry, 9*(1), 268–283. https://doi.org/10.5334/cpsy.147

Der-Avakian, A., D’Souza, M. S., Pizzagalli, D. A., & Markou, A. (2013). Assessment of reward responsiveness in the response bias probabilistic reward task in rats: Implications for cross-species translational research. *Translational Psychiatry, 3*(8), e297. https://doi.org/10.1038/tp.2013.74

Dillon, D. G., Belleau, E. L., Origlio, J., McKee, M., Jahan, A., Meyer, A., Souther, M. K., Brunner, D., Kuhn, M., Ang, Y. S., Cusin, C., Fava, M., & Pizzagalli, D. A. (2024). Using drift diffusion and RL models to disentangle effects of depression on decision-making vs. learning in the Probabilistic Reward Task. *Computational Psychiatry, 8*(1), 46–69. https://doi.org/10.5334/cpsy.108

Esfand, S. M., Null, K. E., Duda, J. M., de Leeuw, J., & Pizzagalli, D. A. (2024). Lifetime history of major depressive disorder is associated with decreased reward learning: Evidence from a novel online version of the probabilistic reward task. *Journal of Affective Disorders, 350*, 1007–1015. https://doi.org/10.1016/j.jad.2024.01.133

Huys, Q. J. M., Pizzagalli, D. A., Bogdan, R., & Dayan, P. (2013). Mapping anhedonia onto reinforcement learning: A behavioural meta-analysis. *Biology of Mood & Anxiety Disorders, 3*, Article 12. https://doi.org/10.1186/2045-5380-3-12

Iturra-Mena, A. M., Kangas, B. D., Luc, O. T., Potter, D., & Pizzagalli, D. A. (2023). Electrophysiological signatures of reward learning in the rodent touchscreen-based Probabilistic Reward Task. *Neuropsychopharmacology, 48*(4), 700–709. https://doi.org/10.1038/s41386-023-01532-4

Kaiser, R. H., Treadway, M. T., Wooten, D. W., Kumar, P., Goer, F., Murray, L., Beltzer, M., Pechtel, P., Whitton, A., Cohen, A. L., Alpert, N. M., El Fakhri, G., Normandin, M. D., & Pizzagalli, D. A. (2018). Frontostriatal and dopamine markers of individual differences in reinforcement learning: A multi-modal investigation. *Cerebral Cortex, 28*(12), 4281–4290. https://doi.org/10.1093/cercor/bhx281

Lawlor, V. M., Webb, C. A., Wiecki, T. V., Frank, M. J., Trivedi, M., Pizzagalli, D. A., & Dillon, D. G. (2020). Dissecting the impact of depression on decision-making. *Psychological Medicine, 50*(10), 1613–1622. https://doi.org/10.1017/S0033291719001570

Luc, O. T., Pizzagalli, D. A., & Kangas, B. D. (2021). Toward a quantification of anhedonia: Unified matching law and signal detection for clinical assessment and drug development. *Perspectives on Behavior Science, 44*(4), 517–540. https://doi.org/10.1007/s40614-021-00288-w

Pizzagalli, D. A. (2026). Probing biomarkers and clinical utility of reward learning across species using the Probabilistic Reward Task: 20 years of findings. *Nature Mental Health, 4*(7), 1066–1087. https://doi.org/10.1038/s44220-026-00631-7

Pizzagalli, D. A., Evins, A. E., Schetter, E. C., Frank, M. J., Pajtas, P. E., Santesso, D. L., & Culhane, M. (2008). Single dose of a dopamine agonist impairs reinforcement learning in humans: Behavioral evidence from a laboratory-based measure of reward responsiveness. *Psychopharmacology, 196*(2), 221–232. https://doi.org/10.1007/s00213-007-0957-y

Pizzagalli, D. A., Iosifescu, D., Hallett, L. A., Ratner, K. G., & Fava, M. (2008). Reduced hedonic capacity in major depressive disorder: Evidence from a probabilistic reward task. *Journal of Psychiatric Research, 43*(1), 76–87. https://doi.org/10.1016/j.jpsychires.2008.03.001

Pizzagalli, D. A., Jahn, A. L., & O’Shea, J. P. (2005). Toward an objective characterization of an anhedonic phenotype: A signal-detection approach. *Biological Psychiatry, 57*(4), 319–327. https://doi.org/10.1016/j.biopsych.2004.11.026

Sailer, U., Wurm, F., & Pfabigan, D. M. (2024). Social and non-social feedback stimuli lead to comparable levels of reward learning and reward responsiveness in an online probabilistic reward task. *Behavior Research Methods, 56*(5), 5161–5177. https://doi.org/10.3758/s13428-023-02255-6

Santesso, D. L., Dillon, D. G., Birk, J. L., Holmes, A. J., Goetz, E., Bogdan, R., & Pizzagalli, D. A. (2008). Individual differences in reinforcement learning: Behavioral, electrophysiological, and neuroimaging correlates. *NeuroImage, 42*(2), 807–816. https://doi.org/10.1016/j.neuroimage.2008.05.032

Tripp, G., & Alsop, B. (1999). Sensitivity to reward frequency in boys with attention deficit hyperactivity disorder. *Journal of Clinical Child Psychology, 28*(3), 366–375. https://doi.org/10.1207/S15374424jccp280309

Vrieze, E., Pizzagalli, D. A., Demyttenaere, K., Hompes, T., Sienaert, P., de Boer, P., Schmidt, M., & Claes, S. (2013). Reduced reward learning predicts outcome in major depressive disorder. *Biological Psychiatry, 73*(7), 639–645. https://doi.org/10.1016/j.biopsych.2012.10.014

Whitton, A. E., Kakani, P., Foti, D., Van’t Veer, A., Haile, A., Crowley, D. J., & Pizzagalli, D. A. (2016). Blunted neural responses to reward in remitted major depression: A high-density event-related potential study. *Biological Psychiatry: Cognitive Neuroscience and Neuroimaging, 1*(1), 87–95. https://doi.org/10.1016/j.bpsc.2015.09.007
