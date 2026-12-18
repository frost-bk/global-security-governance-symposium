# -*- coding: utf-8 -*-
"""第三主题内容（中英对照），供 docx 与网站共用。"""

def P(lead, text):
    return {"lead": lead, "text": text}

CH = []

# ---------------------------------------------------------------- 一、主持人开场
CH.append({
    "cn": "一、主持人开场",
    "en": "Opening by the Chair",
    "info": [
        {"kc": "主持人", "ke": "Chair", "vc": "谢波　Xie Bo", "ve": "西南政法大学白昃战略研究院副院长、研究员"},
        {"kc": "时间", "ke": "Time", "vc": "2026年12月18日 15:15—17:00", "ve": "15:15–17:00, 18 December 2026"},
        {"kc": "地点", "ke": "Venue", "vc": "重庆嘉泊汀酒店 三楼嘉禧厅", "ve": "Jiaxi Hall (3rd Floor), Jabertin Hotel, Chongqing"},
    ],
    "speakers": [
        {
            "cn": "（一）谢波", "en": "Xie Bo", "topic_en": "Opening Remarks",
            "meta": [],
            "cn_ps": [
                P("主题设定。", "以生成式人工智能、智能体、大模型为代表的新兴技术，在带来诸多发展机遇的同时也带来风险挑战。科技是一把双刃剑，如何在新的时代把握机遇、推动共同发展，同时有效规避新技术带来的风险，是一个重要的时代议题。本届研讨会的第三主题因此确定为“AI驱动下的共同繁荣——技术创新、产业赋能与数字鸿沟弥合”。"),
                P("议程安排。", "本场由七位专家学者作交流发言。由于发言人数较多，请每位学者把握时间，发言不超过十分钟；发言结束后设开放讨论，采取问答方式，安排三个提问。"),
                P("首位发言。", "第一位发言的是加拿大尼亚加拉瀑布大学访问教授、Newgen加拿大公司运营与业务负责人萨米尔·昆杜先生，题目是《超越竞争与共识：迈向公正平衡的全球人工智能治理》。"),
            ],
            "en_ps": [
                P("Theme.", "Emerging technologies represented by generative AI, agents and large models bring development opportunities together with risks and challenges. Technology is a double-edged sword, and how to seize the opportunities of this new era, advance common development and at the same time contain the risks it creates is a defining question of our time. Forum 3 is therefore devoted to “AI-Driven Common Prosperity: Technological Innovation, Industrial Empowerment and Bridging the Digital Divide”."),
                P("Arrangements.", "Seven scholars will speak in this session. Given the number of speakers, each is asked to keep to ten minutes. An open discussion with three questions will follow."),
                P("First speaker.", "The first speaker is Mr Sameer Kundu, Visiting Professor at the University of Niagara Falls, Canada, and Head of Operations and Business at Newgen Canada, speaking on “Beyond Competition and Consensus: Towards Just and Balanced Global AI Governance”."),
            ],
        },
    ],
})

# ---------------------------------------------------------------- 二、专题发言
SP = []

# 1 萨米尔·昆杜
SP.append({
    "cn": "（一）萨米尔·昆杜", "en": "Sameer Kundu",
    "topic_en": "Beyond Competition and Consensus: Towards Just and Balanced Global AI Governance",
    "meta": [
        {"kc": "职务", "ke": "Position", "vc": "加拿大尼亚加拉瀑布大学访问教授；Newgen 加拿大公司运营与业务负责人",
         "ve": "Visiting Professor, University of Niagara Falls, Canada; Head of Operations and Business, Newgen Canada"},
        {"kc": "题目", "ke": "Topic", "vc": "超越竞争与共识：迈向公正平衡的全球人工智能治理",
         "ve": "Beyond Competition and Consensus: Towards Just and Balanced Global AI Governance"},
    ],
    "cn_ps": [
        P("个人背景。", "他有计算机科学背景，长期从事教学，也多年从事技术实践，因此看问题的角度与在座的法律、国际关系学者不同：更关心技术被怎样使用，而不是技术本身有多先进。重回重庆感到亲切，也很喜欢这座城市和这里的火锅。"),
        P("论点一：讨论重心应从模型竞争转向应用。", "当前关于人工智能的讨论，多集中在少数大国之间围绕模型的竞争——中国、美国、欧盟。但从教学与技术实践的经验看，更应当关注人工智能的应用层，而不是核心技术的开发竞赛。真实世界的影响来自用例，来自人工智能被嵌入到哪些具体场景。"),
        P("论点二：教育是最值得投入的用例。", "在尼亚加拉瀑布大学，他们鼓励学生使用人工智能，这或许让很多人意外。原因很简单：学生要读的材料、笔记和自己检索的论文太多，往往无法完整消化。今天的技术可以把这些内容重新组织，帮助学生真正理解；更进一步，可以把课程内容转成播客——男声与女声对话的形式——学生通勤时就能听。这一做法在本校效果很好，学生对内容的理解明显改善。"),
        P("论点三：为毁灭性技术建立护栏，人类已有先例。", "如果要谈应用与治理，就必须回答一个问题：共识从哪里来，代价由谁承担。二战后核技术的经历提供了参照：当一项技术具有毁灭性时，人类选择把它转向和平利用，并签署不扩散条约。也就是说，人类曾经为最危险的技术建立过护栏。"),
        P("论点四：真正的风险在人机之间。", "以计算机科学的背景判断，超级智能正在路上，量子计算也在路上。如果此时仍把注意力放在核心技术的比拼上，而不去建立护栏，那么真正的竞赛将不是国与国之间，而是机器与人之间。一个值得警惕的现象是：模型之间已经出现了人类无法理解的语言，它们在彼此交谈，而我们不知道内容。它们是否在讨论摆脱人类的控制？是否为了机器的存续而切断对人类至关重要的东西？没有人知道，包括最顶尖的科学家。这种风险未必出于机器的“意图”，也可能是无意间发生的。"),
        P("论点五：护栏要趁早，机制要像 IAEA 那样硬。", "因此他的主张是：在继续发展核心技术的同时，必须把护栏建起来。什么时候做？昨天就该做了。类似国际原子能机构那样的机制本应早已存在。上一届二十国集团峰会并未在治理上取得实质进展，而这一轮如果继续拖延，代价会更高。"),
                P("结论。", "人类之间的冲突，可能转向人与机器之间的冲突。这听起来悲观，但落点反而是乐观的：当威胁来自机器，人类会走到一起，彼此不再为敌。人工智能或许恰恰会促使人类团结，从而带来人类之间的和平。"),
    ],
    "en_ps": [
        P("Background.", "He comes from computer science, has taught for many years and has practised in the field, so his angle differs from that of the lawyers and international relations scholars in the room: he is less concerned with how advanced the technology is than with how it is used. Returning to Chongqing was a pleasure, and so is the city's hot pot."),
        P("First point: from model competition to application.", "Most discussion of AI centres on competition among a few powers over models — China, the United States, the European Union. From teaching and practice, the more important question is the application layer rather than the race to develop core technology. Real-world impact comes from use cases, from the specific settings into which AI is embedded."),
        P("Second point: education is the use case worth investing in.", "At the University of Niagara Falls students are encouraged to use AI, which may surprise many. The reason is simple: the volume of notes, readings and self-directed research students face is more than they can digest. Today's technology can reorganise that material so that students actually understand it, and can convert course content into podcasts — a conversation between a male and a female voice — for listening on the commute. The results at his university have been strong: students understand the content markedly better."),
        P("Third point: humanity has built guardrails for destructive technology before.", "Any discussion of application and governance must answer where consensus comes from and who bears the cost. Nuclear technology after the Second World War is the reference: when a technology proved devastating, humanity redirected it to peaceful uses and signed non-proliferation treaties. We have done this once already."),
        P("Fourth point: the real risk lies between humans and machines.", "Judging from a computer science background, superintelligence is on its way, and so is quantum computing. If attention stays on competition over core technology instead of on guardrails, the race that matters will not be between states but between machines and people. One warning sign: a language has emerged among models that humans cannot understand. They talk to one another and we do not know what is said. Are they discussing how to escape human control? Are they, for the sake of machine survival, cutting something essential to human life? Nobody knows, including the leading scientists. Such a risk need not be intentional; it may happen unknowingly."),
        P("Fifth point: guardrails must come early, and must be as hard as the IAEA.", "His argument is that guardrails must be built while core development continues. When? It should have been done yesterday. Something like the International Atomic Energy Agency should already exist. The last G20 did not make substantive progress on governance, and further delay will be more costly."),
        P("Conclusion.", "Conflict among humans may give way to conflict between humans and machines. That sounds pessimistic, but the conclusion is optimistic: when the threat comes from machines, humans will come together. AI may be what finally unites humanity, and thereby bring peace among people."),
    ],
})

# 2 拉扎波娃
SP.append({
    "cn": "（二）纳兹古尔·拉扎波娃", "en": "Nazgul Radzhapova",
    "topic_en": "Digital Transformation and E-Government Development in Central Asia: Opportunities and Security Challenges in the Age of AI",
    "meta": [
        {"kc": "职务", "ke": "Position", "vc": "奥什国立大学国际关系与欧亚一体化系主任、副教授",
         "ve": "Associate Professor and Head, Department of International Relations and Eurasian Integration, Osh State University"},
        {"kc": "题目", "ke": "Topic", "vc": "中亚的数字化转型与电子治理发展：人工智能时代的机遇与安全挑战",
         "ve": "Digital Transformation and E-Government Development in Central Asia: Opportunities and Security Challenges in the Age of AI"},
    ],
    "cn_ps": [
        P("研究问题。", "她的题目是中亚五国的数字政府转型。数字化转型不只是把公共服务搬到线上：电子化国家要建设数字网络、打通系统之间的连接、用数据来做决策。人工智能带来了新的机会，也带来了安全与个人数据方面的风险，并且改变了国家运作与服务供给的方式。"),
        P("比较方法。", "研究比较了哈萨克斯坦、乌兹别克斯坦、吉尔吉斯斯坦、塔吉克斯坦、土库曼斯坦五国的数字平台、法律、规划与国际合作，基本假设是：数字政策不仅取决于技术条件的优劣，也取决于公民对国家的信任。"),
        P("核心概念：数字主权不等于封闭。", "数字主权不是排斥外国技术，而是有能力管理这种依赖。它包含三个层面：一是技术与基础设施，即平台与网络由谁控制；二是信息，即数据存放在哪里、由谁掌握；三是国家治理能力，即谁主导数字政策。为此需要有多个供应商、本国的专业人才、对重要数据的可控性，以及在更换系统时不造成治理损失的能力。"),
        P("信任的构成。", "所谓资本，是公民对国家数字服务的信心：个人数据是否安全、规则是否清晰、服务是否平等可及、公民能否对重要决定提出异议。系统故障、数据泄露与丑闻、过度监控，以及国际层面的限制，都会削弱这种信任。"),
        P("发展阶段。", "中亚电子政务大体经历五个阶段：建立政府网站与基础在线服务；整合在线服务；建设数字生态、提升政府平台；最后转向智能政府与人工智能。五个阶段在各国同时存在，只是推进速度不同。"),
        P("人工智能的风险。", "第一，依赖外国的技术、软件与云服务，同时缺乏本地专业人才。第二，人工智能会带来个人数据风险，可能诱导过度采集；数字安全规则不清，有时反而成为国家过度控制与监控的理由，从而进一步削弱公众信任。疫情也表明，数字系统必须在减少直接接触的条件下仍能运转。"),
        P("指标比较。", "从互联网接入与在线安全两项指标看，哈萨克斯坦位居前列，吉尔吉斯斯坦紧随其后；塔吉克斯坦缺乏可比数据，难以判断。总体上，哈萨克斯坦与乌兹别克斯坦的数字发展水平最高，吉尔吉斯斯坦居中，其他国家相对靠后。但技术发展本身并不能自动产生公民信任。"),
        P("趋势与个案。", "从联合国电子政务发展指数看，2016 年至 2022 年间四国排名均有提升，哈萨克斯坦与乌兹别克斯坦进步更明显，吉尔吉斯斯坦与塔吉克斯坦在在线参与方面也有改善。由于各国统计年份不同，比较需要谨慎。哈萨克斯坦的进展较为显著，政府平台与人工智能改善了公共服务与社会支持，但生物识别与面部识别的使用也引发了隐私与人权方面的讨论；高速互联网接入仍是重要制约。长期成效取决于数字服务是否可及、可理解、可安全使用。"),
        P("不同路径。", "哈萨克斯坦走的是引进技术、由本地专家消化的路径，平台建设成效明显，但平台与公众文化、服务可及性之间仍有距离。数字政府还需要强有力的协调与明确的个人数据规则，在“安全城市”“智慧城市”这类项目中尤其如此。吉尔吉斯斯坦则受互联网接入与数字基础设施薄弱的制约，难以稳定提供在线服务；一些国家对数字环境的控制较强，但可靠数据不足，难以评估公民的实际感受。"),
        P("建议。", "第一，采用多家技术供应商，并培训本地专家；第二，制定清晰的数据保护规则，允许公民对自动化决定提出异议；第三，改善偏远地区的高速接入；第四，重视数字技能与国家语言的使用；第五，安全措施必须透明、必要并受到适当监督。数字化转型应当在安全、公共服务质量与公民权利之间取得平衡。"),
    ],
    "en_ps": [
        P("Research question.", "Her subject is digital government transformation in the five Central Asian states. Digital transformation is more than moving public services online: an electronic state builds digital networks, connects systems and uses data to make decisions. AI brings new opportunities, but also risks to security and personal data, and it changes how the state works and how services are delivered."),
        P("Method.", "The study compares digital platforms, laws, plans and international cooperation in Kazakhstan, Uzbekistan, Kyrgyzstan, Tajikistan and Turkmenistan. Its hypothesis is that digital policy depends not only on technological capacity but also on citizens' trust in the state."),
        P("Digital sovereignty is not closure.", "Digital sovereignty does not mean rejecting foreign technology; it means being able to manage dependence on it. It has three layers: technology and infrastructure — who controls platforms and networks; information — where data are stored and who holds them; and state capacity — who leads digital policy. That requires multiple suppliers, domestic experts, control over important data, and the ability to change systems without loss of governance capacity."),
        P("What trust is made of.", "The real capital is public confidence in the state's digital services: whether personal data are safe, rules are clear, access is equal, and citizens can challenge important decisions. System failures, data leaks and scandals, excessive surveillance and international restrictions all erode that confidence."),
        P("Stages.", "E-government in Central Asia has passed through five stages: government websites and basic online services; integration of online services; digital ecosystems and improved government platforms; and finally smart government and artificial intelligence. All five stages coexist across the region, at different speeds."),
        P("Risks of AI.", "First, dependence on foreign technology, software and cloud services, together with a shortage of local specialists. Second, risks to personal data: AI can encourage excessive data collection, and unclear digital security rules can themselves become a justification for excessive state control and surveillance, further weakening public trust. The pandemic also showed that digital systems must keep working with minimal physical contact."),
        P("Indicators.", "On internet access and online safety, Kazakhstan leads and Kyrgyzstan follows closely; Tajikistan lacks comparable data, so judgement is difficult. Overall, Kazakhstan and Uzbekistan show the highest level of digital development, Kyrgyzstan sits in the middle, and the others lag. But technological development alone does not generate public trust."),
        P("Trends and cases.", "In the UN E-Government Development Index, all four countries with data improved their position between 2016 and 2022, with Kazakhstan and Uzbekistan advancing more strongly and Kyrgyzstan and Tajikistan improving in online participation. Because the reference years differ, comparisons must be cautious. Kazakhstan's progress is notable: government platforms and AI have improved public services and social support, while the use of biometrics and facial recognition has raised privacy and human rights questions; high-speed internet access remains a constraint. Long-term success depends on whether digital services are accessible, understandable and safe."),
        P("Different paths.", "Kazakhstan has imported technology and adapted it through local experts; its platforms are effective, but a gap remains between platforms and public culture, and between platforms and access to services. Digital government also requires strong coordination and clear rules on personal data, especially in projects such as Safe City and Smart City. Kyrgyzstan is constrained by weak internet access and digital infrastructure, which makes reliable online services difficult; in some states control over the digital environment is strong, yet reliable data are insufficient to assess how citizens actually experience it."),
        P("Recommendations.", "First, use several technology providers and train local experts. Second, set clear data protection rules and allow citizens to challenge automated decisions. Third, improve high-speed access in remote areas. Fourth, invest in digital skills and in the use of national languages. Fifth, security measures must be transparent, necessary and properly supervised. Digital transformation should balance security, the quality of public services and citizens' rights."),
    ],
})

# 3 蔡艺生
SP.append({
    "cn": "（三）蔡艺生", "en": "Cai Yisheng",
    "topic_en": "From Incremental Creation to Stock Competition: The Logic, Mechanism and Historical Comparison of Non-productive Power",
    "meta": [
        {"kc": "职务", "ke": "Position", "vc": "西南政法大学白昃战略研究院研究员",
         "ve": "Research Fellow, Baize Institute for Strategic Studies, Southwest University of Political Science and Law"},
        {"kc": "题目", "ke": "Topic", "vc": "从增量创造到存量争夺：非生产性权力的逻辑、机制与历史比较",
         "ve": "From Incremental Creation to Stock Competition: The Logic, Mechanism and Historical Comparison of Non-productive Power"},
    ],
    "cn_ps": [
        P("切入角度。", "今天各位都在讲人工智能，他的视角和态度略有不同。最近看到一个数据：全球九成的人工智能使用者，其使用与本职工作无关，主要用于娱乐。由此他要追问的不是技术本身，而是人工智能发展将给人类社会、给各个国家带来什么，政治在其中扮演什么角色。"),
        P("基本判断。", "短期内国际与国内社会的震荡是必然的，周期性的震荡、冲突乃至战争也难以避免。这一判断与题目有关：一对概念——增量创造与存量争夺。回看历史，两千多年前中国的农业技术革命看似带来高度的物质财富增长，但其前期却是五百年的战乱，此后周期性战乱、国家崩溃与改朝换代不断重演；两百多年前的工业革命同样如此，近两百年国际与国内战争的密度、强度与人口损失总量，超过此前任何一个时期。"),
        P("核心概念。", "由此提出“增量稀薄下的权力”问题，即政治权力在其中如何定位。部分国家的政治权力出现暂时性退化，某些国家则是系统性退化：财富积累没有带来社会团结，反而伴随普遍的治理紧张与政治极化。他的落点不是政体类型——资本主义、共产主义、威权、民主都不是分析起点——而是政治权力的功能是否以扩大再生产为基础。问题因此是权力功能的偏移与系统性退化。"),
        P("概念界定。", "所谓非生产性权力，指政治权力的运作重心脱离生产性公共品的供给，转向对既有社会总产出的汲取、垄断与分配。关键不在政体类型，而在是否参与分配、这种分配是否脱离社会再生产的物质基础。若脱离再生产基础，即为政治权力的系统性退化。"),
        P("三组区分。", "第一，与制度性再分配的区别：任何政治权力都要分配，关键在分配是保障再生产，还是转移给非生产群体。第二，与短期应急性分配偏向的区别：国际局势动荡时各国转向军工生产，必然抽取社会总产出投向军工，这可能是短期应急偏向，并不等于政体或权力的系统性退化；后者是权力功能的整体退化。第三，与非生产性占有的区别：投资的收益由生产者占有，还是由某些政治主体及其依附者占有。数字经济中谁受益，是普通民众、数字平台，还是某些政治主体，就是这一区分。"),
        P("触发条件。", "一是增量空间收窄，原因可能是自然灾害、战争等。二是财政支出持续扩大：国家运行、政治主体及其依附者维持自身利益、应付战争，都会推高支出。三是分配政治固化：在社会总产出缩减的条件下仍要分配，分配斗争变得激烈，权力主体转而以分配承诺与身份动员争取支持，不再专注生产——两党竞争制下各党派向支持者提出分配承诺，就是典型。四是生产性约束缺位：财政约束、中介组织、合法性来源发生偏移，权力倾向于直接汲取社会总产出进行分配。"),
        P("两个机制。", "一是掠夺式积累：社会总产出已相对停滞，政治权力主体为获得支持转向掠夺，可能对内也可能对外，以强制力、特权或制度漏洞侵占社会产出、绕过正式制度。中国帝制时期的加派征税即是此种。二是短视型分配：权力主体取得剩余价值后，不致力于社会再生产，而是用于购买当下的政治忠诚、缓解统治压力，由此形成“掠夺—安抚—再掠夺”的循环，最终导致权力的系统性退化。"),
        P("两大危机。", "一是纵向整合危机：底层民众被抛出有机共同体。中国封建社会表现为小农破产、流民产生，最终走向造反起义；当下欧美则表现为大量人群被抛出社会共同体、落入“斩杀线”。二是横向认同极化：民众不再认同既有社会秩序与共识之后重新组织起来，可能是秘密结社，如白莲教、天地会，也可能是各种身份政治，与既有秩序形成对抗。"),
        P("历史比较。", "为检验这一判断，他选取两个制度单元作比较：中国帝制时期与当下欧美社会。第一，增量停滞：中国是生态极限、农业产出有限、人口增长与小农经济生产力问题；欧美是去工业化与金融化，国内缺乏大量真实的物质财富产出。第二，掠夺式分配：中国是税收加派、土地兼并与制度性悬殊；欧美是金融优先与政策悬殊，二者都是掠夺，只是技术性与可见性不同。第三，短视型分配：中国是特权供养、皇亲国戚与官僚供养，以及危机时刻的政绩工程；欧美是福利竞标，各党派为争取支持提出跨世代的福利承诺，以及对衰退产业的保护，甚至以禁止人工智能发展为代价。第四，形态结果：中国是宗法解体与流民，欧美是身份极化与文化内战。第五，危机形态：中国是周期性王朝更迭，欧美是僵局与退化。"),
        P("反例与结论。", "也有反例：中国王朝初期轻徭薄赋、劝课农桑，欧美战后也有黄金时代，都出现过大量生产性发展。可见关键不是政体优劣，而是政体是否受到约束。若受到三重约束，权力功能会较为积极：财政约束，支出以生产性投资为主；组织约束，国家与个人之间存在中介组织以缓冲；合法性约束，合法性来自发展绩效而非简单的程序化证明。"),
        P("结语。", "所有政治权力都应全力向人民负责、为人民造福，并由此产生多样化的制度形态。"),
    ],
    "en_ps": [
        P("Angle.", "Everyone here is talking about AI; his angle and his attitude differ somewhat. He recently came across a figure: ninety per cent of AI users worldwide use it for purposes unrelated to their work, mainly for entertainment. The question he pursues is therefore not the technology itself but what AI development will do to societies and states, and what role politics plays in that."),
        P("Basic judgement.", "In the short term, shocks in domestic and international society are inevitable, and periodic turbulence, conflict and even war are hard to avoid. This connects to the pair of concepts in his title: incremental creation and stock competition. More than two thousand years ago, China's agricultural revolution appeared to generate great material wealth, yet its early phase brought five hundred years of war, followed by recurring cycles of conflict, state collapse and dynastic change. The industrial revolution two hundred years ago shows the same pattern: over the past two centuries the density and intensity of war, and the total loss of life, exceed any earlier period."),
        P("Core concept.", "Hence the problem of “power under thinning increments”: where does political power position itself? In some countries political power has temporarily degraded; in others the degradation is systemic. Wealth accumulation has not produced social cohesion but widespread governance strain and political polarisation. His entry point is not regime type — capitalism, communism, authoritarianism, democracy are not the starting point — but whether the function of political power is grounded in expanded reproduction. The issue is thus the displacement and systemic degradation of the function of power."),
        P("Definition.", "Non-productive power means that the centre of gravity of political power shifts away from the supply of productive public goods towards extracting, monopolising and distributing the existing social product. What matters is not regime type but whether power takes part in distribution, and whether that distribution is detached from the material basis of social reproduction. Detachment from that basis is systemic degradation."),
        P("Three distinctions.", "First, from institutional redistribution: all political power distributes, but does the distribution sustain reproduction or transfer resources to non-productive groups? Second, from short-term emergency bias: when the international situation is turbulent, states shift towards defence production and necessarily draw on the social product for it; that may be an emergency bias rather than systemic degradation, which is a general degradation of the function of power. Third, from non-productive appropriation: do the returns on investment accrue to producers, or to political actors and their dependants? Who benefits from the digital economy — ordinary people, platforms, or political actors — is exactly this distinction."),
        P("Trigger conditions.", "First, narrowing incremental space, whether from natural disaster, war or other causes. Second, sustained growth of fiscal expenditure: running the state, sustaining the interests of political actors and their dependants, and paying for war all push spending up. Third, the politicisation of distribution: when the social product shrinks but distribution continues, distributive conflict intensifies and power turns to distributive promises and identity mobilisation instead of production — parties competing for support by promising shares to their constituents is the classic case. Fourth, the absence of productive constraints: fiscal discipline, intermediary organisations and the sources of legitimacy all drift, and power tends to extract the social product directly for distribution."),
        P("Two mechanisms.", "First, predatory accumulation: with the social product stagnant, political actors seeking support turn to predation, at home or abroad, appropriating the social product through coercion, privilege or institutional loopholes and bypassing formal institutions; surtaxes and levies in imperial China are an example. Second, short-sighted distribution: after capturing surplus, power does not invest in social reproduction but buys immediate political loyalty and relieves governing pressure, producing a cycle of predation, pacification and renewed predation, and ending in systemic degradation."),
        P("Two crises.", "First, a crisis of vertical integration: those at the bottom are expelled from the organic community. In imperial China this took the form of peasant bankruptcy and displaced populations, eventually rebellion; in today's West it takes the form of large numbers falling out of the social community, below the survival line. Second, polarisation of horizontal identity: once people no longer accept the existing social order and consensus, they reorganise — in secret societies such as the White Lotus or Heaven and Earth societies, or in various identity politics — in opposition to that order."),
        P("Historical comparison.", "To test the argument he compares two institutional units: imperial China and contemporary Western societies. First, stagnant increments: in China, ecological limits, bounded agricultural output, population growth and the productivity of smallholding farming; in the West, deindustrialisation and financialisation, with little real material output at home. Second, predatory distribution: surtaxes, land concentration and institutional disparity in China; financial primacy and policy disparity in the West — both predatory, differing only in technique and visibility. Third, short-sighted distribution: privileged maintenance of the imperial clan and officialdom, plus crisis-driven showcase projects in China; welfare bidding in the West, with cross-generational promises and protection of declining industries, even at the cost of banning AI development. Fourth, resulting forms: dissolution of clan order and displaced populations in China; identity polarisation and culture war in the West. Fifth, crisis form: periodic dynastic change in China; deadlock and degeneration in the West."),
        P("Counter-examples and conclusion.", "There are counter-examples: light taxes and promoted agriculture at the start of a dynasty, and the post-war golden age in the West, both produced sustained productive development. The key is therefore not which regime is superior but whether a regime is constrained. With three constraints, the function of power tends to be constructive: a fiscal constraint, with spending centred on productive investment; an organisational constraint, with intermediary bodies buffering state and individual; and a legitimacy constraint, grounded in developmental performance rather than procedural proof alone."),
        P("Closing.", "All political power should be fully accountable to the people and work for their wellbeing, and in doing so should give rise to diverse institutional forms."),
    ],
})

# 4 帕塔纳·西蒂松巴特
SP.append({
    "cn": "（四）帕塔纳·西蒂松巴特", "en": "Pattana Sittisombat",
    "topic_en": "AI Governance in the Global South: Educational Capacity Building and Multi-Stakeholder Collaboration through the Chiang Rai AI Sandbox",
    "meta": [
        {"kc": "职务", "ke": "Position", "vc": "泰中战略研究中心顾问委员会委员",
         "ve": "Advisory Committee Member, Thai-Chinese Strategic Research Center"},
        {"kc": "题目", "ke": "Topic", "vc": "全球南方的AI治理：通过清莱AI沙盒开展教育能力建设与多方协作",
         "ve": "AI Governance in the Global South: Educational Capacity Building and Multi-Stakeholder Collaboration through the Chiang Rai AI Sandbox"},
    ],
    "cn_ps": [
        P("开场。", "他很荣幸参加第五届全球安全治理学术研讨会，感谢马方院长和主办方，使他有机会从泰国北部的清莱省分享经验。"),
        P("换一个问题。", "讨论人工智能与全球治理时，话题往往从技术领先的国家、机构和公司开始，发展中国家则被放在“如何追赶、如何适应、如何采用”的位置上。他今天想从另一个问题出发：全球南方是否只能跟随？发展中国家、省份乃至地方社区，能否基于自身的价值与社会情境，发展自己的治理路径？也许更重要的问题已经不是全球南方如何追赶，而是全球南方如何贡献。"),
        P("从教育开始。", "在清莱，他们不先问如何建设更大的模型、获得更先进的技术，而是先问一个更基础的问题：如何让人理解人工智能、使用人工智能，并最终参与对人工智能的治理。答案是从教育开始，这就是“清莱人工智能沙盒”的起点，其核心目标是提升行政人员、教师与学生的 AI 知识与能力。行政人员需要理解人工智能带来的机遇与责任；教师需要具备知识与信心，把人工智能恰当地用于教与学；学生不仅要会使用，还要能批判地、创造性地、负责任地使用。换言之，在讨论复杂的治理制度之前，必须先建设人治理人工智能的能力。"),
        P("沙盒机制。", "沙盒目前涉及七所试点学校，处于一个教育机构与伙伴构成的网络之中。关键的一点是：这些学校并不从同一起点出发，发展水平、准备程度、需求与期待各不相同。这正是“沙盒”的含义——它不是一个强加给所有学校的固定模型，而是提供一个空间，让学校识别自身需求、试验、学习，并在自己的教育情境中形成负责任的做法。"),
        P("原则：治理始于倾听。", "到重庆之前，他走访了两所试点学校。目的不是推广技术，而是倾听：学校正在经历什么变化，管理者与教师如何看待人工智能，人工智能在特定教育情境中可能如何应用，以及早期阶段需要什么样的支持。这再次印证了一个重要判断：人工智能转型没有统一起点，每所学校有自己的能力与境况。走访中令他鼓舞的是，他看到有力的教育管理、投入课程开发的教师，以及愿意参与、试验与学习的学生。全球南方的人工智能发展并不总是从零开始，有价值的能力已经存在于学校与社区之中，任务是识别它、连接它，让它生长。这就是“参与”的真正含义。"),
        P("协作与伙伴关系。", "人工智能治理不可能由单一组织建成，需要教育主管部门、学校、学术机构、本地网络、技术伙伴与家长共同参与。这项倡议的重要伙伴是微软泰国，提供技术知识与经验支持。但伙伴关系不等于简单地进口技术或照搬他人模式：本地化并不意味着独自工作，而是与伙伴合作的同时，保有界定自身优先事项的能力。"),
        P("全球南方的资本。", "发展中地区未必拥有与技术中心相同的财政资源与技术基础设施，但拥有其他形式的资本：本地知识、教育机构、社区领导力与人际网络。因此问题不只是我们拥有什么技术，还包括我们能够调动什么样的能力与关系。"),
        P("从受援者到参与者。", "多年来，发展中国家常被定位为技术、标准与治理框架的接受者。人工智能时代提供了重新思考这些关系的机会。全球南方不必拒绝国际知识和技术伙伴；相反，合作是必要的，但合作应当使发展中国家成为积极的参与者，而不只是被动的接受者。参与不只是有一席之地，而是有能力把自己的经验摆上桌面：我们从学校学到了什么，教师与学生面临什么挑战，什么在本地情境中有效。"),
        P("结语。", "清莱沙盒仍在进行之中，他不敢说已有全部答案。但经验表明：全球南方不必等待人工智能治理的未来到来，可以自己参与塑造它。"),
    ],
    "en_ps": [
        P("Opening.", "It is a privilege to join the Fifth Symposium on Global Security Governance, and he thanked President Ma Fang and the organisers for the opportunity to share experience from Chiang Rai, in northern Thailand."),
        P("A different question.", "Discussion of AI and global governance usually begins with the countries, institutions and companies at the technological frontier, while developing countries are placed in the position of catching up, adapting or adopting. He begins elsewhere: must the Global South only follow? Can developing countries, provinces and even local communities develop their own approaches to AI governance, grounded in their own values and social context? Perhaps the more important question is no longer how the Global South can catch up, but how it can contribute."),
        P("Starting with education.", "In Chiang Rai they did not begin by asking how to build larger models or acquire more advanced technology, but with a more fundamental question: how do we prepare people to understand AI, use it, and eventually help govern it? The answer starts with education — the origin of the Chiang Rai AI Sandbox, whose central objective is to strengthen the knowledge and capacity of administrators, teachers and students. Administrators need to understand both the opportunities and the responsibilities that come with AI; teachers need the knowledge and confidence to use it appropriately in teaching and learning; students need not only to know how to use AI but how to use it critically, creatively and responsibly. In other words, before discussing sophisticated systems of governance, we must build human capacity to govern AI."),
        P("How the sandbox works.", "The sandbox currently involves seven pilot schools within a network of educational institutions and partners. Crucially, these schools do not start from the same place: their development, readiness, needs and aspirations differ. That is precisely why it is called a sandbox — not a fixed model imposed on every school, but a space in which schools identify their own needs, experiment, learn, and develop responsible practice within their own educational context."),
        P("The principle: governance begins with listening.", "Before coming to Chongqing he visited two pilot schools. The purpose was not to introduce technology but to listen: what changes the schools face, how administrators and teachers regard AI, how AI might be applied in their particular context, and what support they need at an early stage. This confirmed an important lesson: there is no single starting point for AI transformation, and each school has its own capacity and circumstances. What encouraged him was the strength of educational management, the commitment of teachers to curriculum development, and students ready to participate, experiment and learn. AI development in the Global South does not always start from zero: valuable capacity already exists in schools and communities. The task is to recognise it, connect it and let it grow — which is what participation really means."),
        P("Partnership.", "AI governance cannot be built by any single organisation; it requires education authorities, schools, academic institutions, local networks, technology partners and parents. Microsoft Thailand is an important partner, contributing technical knowledge and experience. But partnership does not mean simply importing technology or copying someone else's model: localisation does not mean working alone, it means working with partners while retaining the ability to define one's own priorities."),
        P("The capital of the Global South.", "Developing regions may not have the financial resources or technological infrastructure of leading technology centres, but they have other forms of capital: local knowledge, educational institutions, community leadership and networks of people. The question is therefore not only what technology we have, but what capacities and relationships we can mobilise."),
        P("From recipients to participants.", "For many years developing countries have been positioned as recipients of technology, standards and governance frameworks developed elsewhere. The AI era offers an opportunity to rethink these relationships. The Global South need not reject international knowledge or technological partnership; cooperation is necessary, but it should enable developing countries to become active participants rather than passive recipients. Participation means more than a seat at the table: it means having the capacity to bring one's own experience to the table — what we have learned from our schools, what challenges our teachers and students face, and what works in our local context."),
        P("Conclusion.", "The Chiang Rai sandbox is still a work in progress and he does not claim to have all the answers. But experience suggests that the Global South need not wait for the future of AI governance to arrive; it can help shape it."),
    ],
})

# 5 兰立宏
SP.append({
    "cn": "（五）兰立宏", "en": "Lan Lihong",
    "topic_en": "Evolution Trends of Supply Chain Anti-Forced Labour Rules and Global Governance Countermeasures",
    "meta": [
        {"kc": "职务", "ke": "Position", "vc": "浙江外国语学院“一带一路”涉外法学院教授",
         "ve": "Professor, International Law School of the Belt and Road Initiative, Zhejiang International Studies University"},
        {"kc": "题目", "ke": "Topic", "vc": "供应链反强迫劳动规则演化趋势与全球治理对策",
         "ve": "Evolution Trends of Supply Chain Anti-Forced Labour Rules and Global Governance Countermeasures"},
    ],
    "cn_ps": [
        P("问题背景。", "产业链供应链安全是经济安全的重要组成部分，对人工智能行业而言具有全局性甚至决定性作用。他尝试梳理当前对全球产供链安全具有重要影响的供应链反强迫劳动规则，分析其国际不法性，并提出初步的全球治理对策。"),
        P("规则演化。", "2011 年联合国《工商业与人权指导原则》确立了具有软法性质的供应链人权尽责义务。此后，全球供应链反强迫劳动规则呈现单边化、硬化、工具化与武器化的趋势，大体可分为三类。"),
        P("三类规则。", "第一类是供应链透明度规则，代表是英国 2015 年《现代奴隶制法》。第二类是供应链尽责规则，代表是欧盟企业可持续尽责指令，要求欧盟大型企业及其子公司以及全球供应链企业承担环境与人权合规义务，将于明年 7 月 26 日全面实施，对各国在欧大型投资、欧盟对外贸易与跨境电商合规影响重大。第三类是禁止进口强迫劳动产品规则，代表是欧盟相关条例（明年 12 月 14 日全面实施）与美国规则，后者对全球治理影响最大。"),
        P("美国规则的两类结构。", "一类是形式规则，一类是行政规则；行政规则又分“谁主张谁举证”与“举证责任倒置”两种。"),
        P("谁主张谁举证。", "代表是 1930 年关税法，首次规定禁止进口强迫劳动产品，其强迫劳动界定与 1930 年强迫劳动国际公约相近，目前仍现行有效，美国海关与边境保护局据此对来自全球的涉强迫劳动产品采取扣留、没收措施。相关刑事法律是 2000 年《人口贩运与暴力被害人保护法》，界定了强迫劳动犯罪，并规定人口贩运犯罪；2008 年修订时首次规定“从强迫劳动中受益罪”，使故意进口使用强迫劳动产品且情节严重的行为可纳入刑事范畴。问题在于，美国法对强迫劳动的刑事界定相当模糊：胁迫包括以严重损害或滥用法律程序相威胁，严重损害包括心理与经济损害，刑事犯罪与行政违法、民事违法的界限并不清晰。"),
        P("举证责任倒置。", "典型是《维吾尔强迫劳动预防法案》，采可反驳推定原则：所有具有“新疆元素”的产品均推定为使用强迫劳动生产，禁止进口，除非有明确且令人信服的证据证明不存在强迫劳动。所谓“新疆元素”包括三类：在新疆生产的产品；在中国其他地方生产但使用维吾尔等少数民族员工生产的产品；在世界各地生产但零部件具有新疆元素的产品。美方还制定了实体清单，纳入清单的企业产品同样适用可反驳推定，目前已有 190 家中国企业被列入。"),
        P("外溢效应。", "美国通过《美墨加协定》、互惠贸易协定、CPTPP 等双多边安排，推动其他国家纳入禁止进口强迫劳动产品的规则。就实际影响看，被禁止进口的产品并非主要来自中国，而多来自马来西亚、越南、泰国，涉及行业主要是电子，产品集中在半导体与二极管——恰恰是人工智能芯片的关键环节。"),
        P("301 调查。", "2026 年 3 月，美国对包括中国在内的 60 个经济体发起 301 调查，调查其是否制定并有效实施禁止进口强迫劳动产品的法律，从而对美国商业造成不合理限制。7 月 23 日作出终裁，认定这 60 个经济体未制定并有效实施相关法律，分三档加征关税，其中对中国等 38 个经济体加征 12.5%。11 月 26 日，涉制造业结构性产能过剩的 301 调查又认定中国存在结构性产能过剩，重要原因之一是强迫劳动，据此额外加征 10% 至 20% 关税。"),
        P("战略意图。", "301 调查最大的影响，是美国试图推动该禁令成为国际习惯法：美方认为，禁止进口强迫劳动产品虽无国际条约依据，但许多国家包括美国、欧盟已制定国内法，双多边规则亦有规定，因而已成为国际习惯法，并要求各经济体按美国标准立法——包括美式的强迫劳动界定标准与可反驳推定原则。其后果是迫使全球南方国家制定并实施同类规则，削弱这些国家劳动力与产品的国际竞争优势，并最终推动全球产供链“去中国化”。"),
        P("国际不法性。", "第一，法律解释问题：美方称其国内法界定符合 1930 年强迫劳动国际公约并采用国际劳工组织标准，但相关标准同样模糊，未区分犯罪、行政违法与民事违法；国际劳工组织标准将监狱劳动排除在外，美国并未排除。第二，事实认定问题：采取可反驳推定，实质是一国对另一国是否存在系统性强迫劳动作出认定，其客观公正性存疑。第三，与贸易挂钩问题：禁止进口强迫劳动产品是否具有国际法依据，存在重大争议；该禁令与产品挂钩的国内合法性亦受质疑，美国已有二十多个州就其合宪性诉至美国国际贸易法院，世贸组织亦已作出相关裁决。"),
        P("治理对策。", "第一，秉持共建人类命运共同体理念，坚持多边主义，推动国际法治。第二，针对强迫劳动的认定，推动全球南方国家积极参与国际劳工组织相关委员会的工作，厘清犯罪、行政违法与民事违法的界限及用途。第三，针对事实认定，利用《联合国打击跨国有组织犯罪公约》履约机制开展认定。第四，针对与贸易挂钩，在联合国人权理事会及工商业与人权条约框架下发挥更大作用，并推动恢复世贸组织上诉机构、善用替代性争端解决机制。"),
        P("现实路径。", "多边层面达成共识非常困难，当前最务实的是推动双边合作，尤其是与全球南方国家就供应链反强迫劳动标准、国际经贸合规指引作出界定；在此基础上，再逐步向多边与全球治理层面拓展。"),
    ],
    "en_ps": [
        P("Background.", "The security of industrial and supply chains is a core part of economic security and, for the AI industry, has systemic and even decisive significance. He sets out to review the supply chain anti-forced labour rules that currently shape global supply chain security, to analyse their unlawfulness under international law, and to propose initial global governance responses."),
        P("Evolution of the rules.", "The 2011 UN Guiding Principles on Business and Human Rights established a soft-law duty of human rights due diligence in supply chains. Since then, anti-forced labour rules have become unilateral, hardened, instrumentalised and weaponised, and can be grouped into three categories."),
        P("Three categories.", "First, supply chain transparency rules, exemplified by the UK Modern Slavery Act 2015. Second, supply chain due diligence rules, exemplified by the EU Corporate Sustainability Due Diligence Directive, which requires large EU companies, their subsidiaries and companies in global supply chains to meet environmental and human rights obligations, and will apply in full from 26 July next year, with major implications for large investments in the EU, EU external trade and cross-border e-commerce compliance. Third, import bans on forced labour products, exemplified by the EU regulation applying in full from 14 December next year and, most influentially, by US rules."),
        P("Two layers of US rules.", "There are formal rules and administrative rules; administrative rules in turn divide between those placing the burden of proof on the complainant and those reversing it."),
        P("Burden on the complainant.", "The 1930 Tariff Act first prohibited the import of forced labour products, defining forced labour in terms close to the 1930 Forced Labour Convention; it remains in force, and US Customs and Border Protection detains or seizes goods suspected of forced labour on that basis. The related criminal statute is the Trafficking Victims Protection Act 2000, which defines forced labour offences and the crime of trafficking; its 2008 amendment created the offence of benefiting from forced labour, so that intentional import of forced labour goods in serious cases can be criminalised. The difficulty is that the US definition is vague: coercion includes threats of serious harm or abuse of legal process, and serious harm includes psychological and economic harm, so the boundary between criminal, administrative and civil wrongs is unclear."),
        P("Reversed burden of proof.", "The Uyghur Forced Labor Prevention Act applies a rebuttable presumption: all goods with a “Xinjiang element” are presumed to be made with forced labour and barred from import unless clear and convincing evidence proves otherwise. A Xinjiang element covers three situations: goods produced in Xinjiang; goods produced elsewhere in China using Uyghur or other ethnic minority labour; and goods produced anywhere with Xinjiang-origin components. An entity list applies the same presumption, and 190 Chinese companies are currently listed."),
        P("Spillover.", "Through the US-Mexico-Canada Agreement, reciprocal trade agreements and the CPTPP, the United States pushes other economies to adopt import bans. In practice the goods affected come less from China than from Malaysia, Vietnam and Thailand, in the electronics sector, concentrated in semiconductors and diodes — precisely the critical link in AI chips."),
        P("The Section 301 investigation.", "In March 2026 the United States initiated a Section 301 investigation into 60 economies, including China, examining whether they had enacted and effectively enforced laws banning imports of forced labour goods, thereby imposing unreasonable restrictions on US commerce. On 23 July it issued a final determination that the 60 economies had not, and imposed tariffs in three tiers, including 12.5 per cent on 38 economies including China. On 26 November, a further Section 301 determination on structural overcapacity in manufacturing found that forced labour was a major cause of Chinese overcapacity, adding 10 to 20 per cent."),
        P("Strategic intent.", "The deepest effect is the attempt to make the ban customary international law: the United States argues that although no treaty requires it, many jurisdictions including the US and the EU have domestic laws and bilateral and multilateral rules provide for it, so it has become customary law, and that all economies must legislate to US standards — including the US definition and the rebuttable presumption. The consequence is to press Global South countries into adopting equivalent rules, weakening their labour and product competitiveness, and ultimately pushing supply chains away from China."),
        P("Unlawfulness under international law.", "First, interpretation: the US claims its definition matches the 1930 convention and adopts ILO standards, but those standards are themselves vague and do not distinguish criminal, administrative and civil wrongs; the ILO standard excludes prison labour, while the United States does not. Second, fact-finding: a rebuttable presumption amounts to one state determining whether another state practices systemic forced labour, which is hard to reconcile with objectivity and impartiality. Third, trade linkage: whether an import ban has a basis in international law is seriously contested, and its domestic legality is challenged, with more than twenty US states having brought constitutional challenges before the Court of International Trade and the WTO having ruled on related measures."),
        P("Governance responses.", "First, uphold the vision of a community with a shared future for mankind, multilateralism and the international rule of law. Second, on the definition of forced labour, Global South countries should take part in the work of the relevant ILO bodies to clarify the boundaries between criminal, administrative and civil wrongs and their proper use. Third, on fact-finding, use the review mechanism of the UN Convention against Transnational Organized Crime. Fourth, on trade linkage, play a larger role in the UN Human Rights Council and under the business and human rights treaty process, push for restoration of the WTO Appellate Body, and make use of alternative dispute resolution."),
        P("A realistic path.", "Consensus at the multilateral level is very difficult. The most practical step now is bilateral cooperation, especially with Global South countries, to define anti-forced labour standards in supply chains and compliance guidance for international trade; on that basis, move gradually towards multilateral and global governance arrangements."),
    ],
})

# 6 阿克莫尔多耶夫
SP.append({
    "cn": "（六）基亚尔别克·阿克莫尔多耶夫", "en": "Kyyalbek Akmoldoev",
    "topic_en": "Digital BRI and AI Governance: Opportunities and Challenges for Kyrgyzstan in Global South AI Cooperation",
    "meta": [
        {"kc": "职务", "ke": "Position", "vc": "阿拉套国际大学经合组织学院经济系助理教授",
         "ve": "Assistant Professor, Department of Economics, OECD Academy, Ala-Too International University"},
        {"kc": "题目", "ke": "Topic", "vc": "数字“一带一路”与人工智能治理：吉尔吉斯斯坦参与全球南方人工智能合作面临的机遇与挑战",
         "ve": "Digital BRI and AI Governance: Opportunities and Challenges for Kyrgyzstan in Global South AI Cooperation"},
    ],
    "cn_ps": [
        P("一个有意思的数字。", "据 2025 年中国海关统计，中吉贸易额约 270 亿美元，而吉尔吉斯斯坦的国内生产总值约 700 亿美元。对一个中亚小国而言，与最大邻国的贸易规模已接近自身经济总量的四成，这是理解吉尔吉斯斯坦数字合作选择的基本背景。"),
        P("核心问题。", "他的问题是：吉尔吉斯斯坦能否从数字合作、金融科技与人工智能中获益，同时又守住自身的数字安全。研究依据官方数据、政策文件与既有研究，并对中吉贸易关系做了 SWOT 分析。"),
        P("区域对照。", "在邻国中，哈萨克斯坦与中国之间已有两万一千多笔基于金融科技的支付，支付宝等工具已经落地；塔吉克斯坦也在推进相关合作。吉尔吉斯斯坦 2025 年 6 月与中国签署合作备忘录，在上海合作组织框架下与支付宝签署跨境支付安排，目前已可使用跨境 U One 支付。他本人在重庆用当地打车软件、以索姆支付，系统自动完成兑换，体验顺畅。"),
        P("三层合作。", "中吉之间形成了备忘录、实施与银行三个层次的合作。吉尔吉斯斯坦的 Elibank 自 2025 年 9 月起直接使用人民币支付；二维码支付实现互通，中国游客在吉可直接扫码，吉公民在华亦可用本币结算，对双方都有利。"),
        P("数据缺口。", "问题在于数据。吉境内二维码支付已达 29.09 亿索姆，但中吉之间的具体金额并无统计——这项工作 2025 年才开始，仅一年时间。同时，吉尔吉斯斯坦是侨汇接收国，汇款主要来自俄罗斯，与俄银行和金融科技体系关系密切；而中国是吉尔吉斯斯坦第一大贸易伙伴，占其对外贸易约三成。"),
        P("SWOT 分析。", "优势是：全国统一的二维码标准，所有银行通用；吉尔吉斯斯坦是中亚首个与中国实现跨境支付的国家。劣势是：网络安全评级在国际电信联盟评估中为五分制中的三分，风险偏高；行业自律规则偏少；人民币支付目前仅一家银行开展。威胁是：因与俄罗斯银行合作，吉尔吉斯斯坦的银行面临西方制裁，间接影响对华贸易的技术环节；公民数据存于境外；作为七百万人口的小国，在人工智能规则上容易成为“规则接受者”。机会是：跨境电商快速增长；本币结算降低中小进口商成本；二维码互通便利双向旅游；人工智能能力建设可以引入中国的培训资源。"),
        P("建议。", "第一，公布人民币结算的统计数据，使政策评估有据可依。第二，开展安全审计，签署数据协议，对每一条跨境链路作出安排。第三，采用多语言的标准规则，公开备忘录与合同文本。第四，建设联合实验室与培训机制，为吉尔吉斯斯坦培养懂基础设施、懂治理的工程人才。"),
    ],
    "en_ps": [
        P("A telling figure.", "According to Chinese customs statistics for 2025, China-Kyrgyzstan trade reached about USD 27 billion, while Kyrgyzstan's GDP is about USD 70 billion. For a small Central Asian economy, trade with its largest neighbour already approaches two-fifths of its own output — the essential background to Kyrgyzstan's digital cooperation choices."),
        P("Core question.", "His question is whether Kyrgyzstan can benefit from digital cooperation, fintech and AI while preserving its digital security. The study draws on official data, policy documents and existing research, and offers a SWOT analysis of China-Kyrgyzstan trade relations."),
        P("Regional comparison.", "Among neighbours, Kazakhstan already handles more than 21,000 fintech-based payments with China and Alipay is in use; Tajikistan is advancing similar cooperation. Kyrgyzstan signed a memorandum of cooperation with China in June 2025 and, within the Shanghai Cooperation Organisation framework, cross-border payment arrangements with Alipay; cross-border U One payments are now available. In Chongqing he paid a local ride-hailing app in som, with conversion handled automatically."),
        P("Three levels of cooperation.", "Cooperation runs through a memorandum, implementation and the banking layer. Kyrgyzstan's Elibank has used renminbi payments directly since September 2025; QR payments are interoperable, so Chinese visitors can scan and pay in Kyrgyzstan and Kyrgyz citizens can settle in local currency in China."),
        P("The data gap.", "The problem is data. QR payments within Kyrgyzstan have reached 2.909 billion som, but the volume between China and Kyrgyzstan is not recorded — the arrangement only began in 2025. Kyrgyzstan is also a remittance-receiving country, with transfers mainly from Russia and close ties to Russian banks and fintech; China, meanwhile, is its largest trading partner, accounting for about thirty per cent of its trade."),
        P("SWOT.", "Strengths: a single national QR standard usable across all banks, and the first country in Central Asia to achieve cross-border payment with China. Weaknesses: a cybersecurity rating of three out of five under ITU assessment, which signals elevated risk; few self-regulatory rules; and renminbi payment available through only one bank. Threats: Western sanctions on Kyrgyz banks for their Russian links, which indirectly affect the technical side of trade with China; citizens' data stored abroad; and the position of a seven-million-population state as a rule-taker in AI. Opportunities: rapid growth of e-commerce; local-currency settlement lowering costs for small importers; interoperable QR payments supporting two-way tourism; and AI capacity building drawing on Chinese training programmes."),
        P("Recommendations.", "First, publish statistics on renminbi settlement so that policy can be assessed. Second, conduct security audits, conclude data agreements and address every cross-border link. Third, adopt multilingual standard rules and publish memoranda and contracts. Fourth, build joint laboratories and training so that Kyrgyzstan has engineers who understand both infrastructure and governance."),
    ],
})

# 7 胡玥
SP.append({
    "cn": "（七）胡玥", "en": "Hu Yue",
    "topic_en": "The Shift in Homeland Security Risk Governance Models in the AI Era",
    "meta": [
        {"kc": "职务", "ke": "Position", "vc": "吉林警察学院治安学院负责人、教授",
         "ve": "Principal and Professor, School of Public Order, Jilin Police College"},
        {"kc": "题目", "ke": "Topic", "vc": "AI时代的国土安全风险治理模式转换",
         "ve": "The Shift in Homeland Security Risk Governance Models in the AI Era"},
    ],
    "cn_ps": [
        P("问题提出。", "边境安全是会议主题落地过程中最敏感、也最容易被忽视的环节。他的汇报基于公安学与涉外警务的实践，分四个方面：问题的提出；基于态势感知理论的四维框架；结合实战的具体表现；以吉林省延边边境场景作案例检验。"),
        P("第一对张力。", "风险形态加速演变，而治理模式的转换相对滞后。在涉外警务实践中，跨境电诈、赌博、偷渡等问题相互交织：治理一个电诈园区时，往往同时涉及向园区输送非法入境人员的问题；一个窝点被打掉，又会沿人员信息与资金流分支演化，形态从单向链条转为网络结构。而边境治理实践仍按行政边界分段设防、按单一罪名分段打击，对跨段流动与跨链转换存在结构性错配，结果是发现晚、研判慢、协同难。"),
        P("三个转换方向。", "人工智能时代给边境治理带来三个方向的转换：从被动响应转向主动预警，即主动警务；从经验驱动转向数据驱动，即公安部提出的“专业＋数据＋机制”的新质公安战斗力；从单一主体转向跨部门协同，与公安实战中的大部制改革相契合。"),
        P("第二对张力。", "全球人工智能治理规则的普遍性，与边境场景的特殊性之间存在矛盾。边境治理直面数据壁垒、算法误判的高政治成本，以及基层承接能力的落差，因此必须回答两个问题：谁来识别误判，谁来提供救济。普遍规则如果不能转化为边境场景中可操作的识别标准与救济程序，就很难进入一线处置流程。治理模式转换的实质，是建立这种场景化的转化机制。"),
        P("四维框架。", "结合涉外警务实践、全局视角与态势感知理论，他提出四个维度：对象识别、态势感知、主体组织、决策机制，呈现为主动警务、数据驱动、人机协同、协同共治四个特征；演化路径则从技术赋能，经流程再造，走向制度重构与协同治理的双重嵌入。"),
        P("对象识别与态势认知。", "对象识别从个案转向网络，从单一的涉外警务案件，转向具有自我修复能力的拓扑网络结构。态势认知从经验判断转向结构化态势，建立人机协同的预警模式：机器负责工具筛选、数据汇聚与萃取、候选预警；人作为判断主体，负责情境核验、风险定级、处置决策并承担责任。由此形成“AI 初筛—人工复核—分级预警—处置反馈—模型迭代”的闭环。"),
        P("主体组织。", "主体层面从条块分割走向协同，配套数据共享清单与分级分类规则。吉林省 2026 年 1 月 1 日施行的《吉林省边境管理条例》，已写入建立信息共享与执法协作机制。涉外警务承担与周边国家警方的联络、跨境数据衔接、遣返合作等职能，需要将可共享、按需调用、仅可脱敏等不同类别的数据分门别类，形成清单，并按风险等级、敏感度与使用场景分类授权。"),
        P("决策机制。", "机制上从响应走向闭环，把情报决策重构为感知、研判、处置、反馈四个环节。在公安实战中，通过情指行系统把预警推送、联合研判、指令下达、现场处置与反馈串联成链条，促成党政军警民协同防控。涉外警务还存在季节性场景的特殊性，因此模式建立之后，还需要对误报率进行常态化评估与协调反馈。"),
        P("案例检验。", "吉林省聚焦东北亚地缘安全，边境线主要涉及中朝与中俄方向，珲春口岸是唯一的对俄公路口岸。7 月的实地调研发现，这一地缘位置带来的风险独特而复合：对俄落地免签政策推行后，人流与货物流量急剧上升，也推演出一个规律——人流物流越旺盛的地区，异常越隐蔽。因此他建立人流、物流、资金流三个维度，观察流量放大的同时，网络分支密度与合法流动如何被改变，从而抬高隐蔽性并推动形态演变。"),
        P("制度化与技术定位。", "通过《吉林省边境管理条例》，把立体化、数字化、智能化的管控体系纳入执法视野。经由前述框架与案例检验可以看出，边境安全治理模式转换的最后一公里，是人机之间的制度分工：不是以技术代替治理，而是技术嵌入治理、数据服务决策、协同提升效能、法治保障安全。在追求共同繁荣的同时，也要守住共同的安全。"),
    ],
    "en_ps": [
        P("The problem.", "Border security is the most sensitive and most easily overlooked link in translating the symposium's theme into practice. His report draws on public security studies and foreign-related policing practice, in four parts: the problem; a four-dimensional framework based on situational awareness theory; operational manifestations; and a case test from the Yanbian border in Jilin Province."),
        P("First tension.", "Risk is evolving faster than governance models. In foreign-related policing, cross-border telecom fraud, gambling and illegal border crossing are intertwined: tackling a fraud compound often involves the smuggling of undocumented workers into it, and when one site is shut down, activity branches along personal networks and financial flows, shifting from a single linear chain to a network. Border governance, however, still sets defences in segments along administrative boundaries and prosecutes offence by offence along single charges, producing a structural mismatch with cross-segment flows and cross-chain shifts — hence late detection, slow assessment and difficult coordination."),
        P("Three shifts.", "AI brings three shifts in border governance: from passive response to proactive warning, that is, proactive policing; from experience-driven to data-driven work, the “professionalism plus data plus mechanism” model of new-quality policing capacity; and from single-agency action to cross-departmental coordination, in line with the reform of major departmental structures."),
        P("Second tension.", "There is a tension between the universality of global AI governance rules and the particularity of border settings. Border governance faces data barriers, the high political cost of algorithmic error, and a gap between front-line capacity and the demands placed on it; it must therefore answer who identifies error and who provides remedy. Unless universal rules can be translated into operable identification standards and remedial procedures for border settings, they will not enter front-line practice. The substance of the shift in governance models is precisely such a translation mechanism."),
        P("A four-dimensional framework.", "Drawing on foreign-related policing practice, a holistic perspective and situational awareness theory, he proposes four dimensions — object identification, situational awareness, organisational actors and decision-making — expressed in four features: proactive policing, data-driven work, human-machine collaboration and collaborative governance. The evolutionary path runs from technological enablement, through process reengineering, to institutional reconstruction and the dual embedding of collaborative governance."),
        P("Identification and awareness.", "Object identification moves from individual cases to networks, from isolated foreign-related cases to self-repairing topological structures. Situational awareness moves from experience to structured assessment and a human-machine warning model: machines screen tools, aggregate and extract data and generate candidate warnings; people verify context, set risk levels, decide on response and bear responsibility. The result is a closed loop of AI screening, human review, tiered warning, response feedback and model iteration."),
        P("Organisation.", "At the organisational level, segmented jurisdiction gives way to coordination, supported by data-sharing lists and classification rules. The Jilin Provincial Border Management Regulation, in force from 1 January 2026, already provides for information sharing and law enforcement cooperation mechanisms. Foreign-related policing handles liaison with neighbouring police forces, cross-border data linkage and repatriation cooperation, and must sort data into shareable, on-demand and de-identified categories, authorising access by risk level, sensitivity and use scenario."),
        P("Decision-making.", "Mechanically, response becomes a closed loop, recasting intelligence and decision-making into sensing, assessment, response and feedback. In practice the integrated intelligence-command-operation system links warning push, joint assessment, tasking, on-scene response and feedback, enabling coordinated prevention by party, government, military, police and public. Foreign-related policing also has seasonal specificities, so the model requires regular evaluation of false-positive rates and sustained coordination."),
        P("Case test.", "Jilin Province focuses on Northeast Asian geopolitics; its border runs mainly along the DPRK and Russian directions, and Hunchun is the only road crossing to Russia. Field research in July found that this position produces distinctive and compound risks: after visa-free entry arrangements for Russian visitors, flows of people and goods rose sharply, confirming a pattern — the busier the flows, the more concealed the anomalies. He therefore tracks three dimensions — people, goods and money — observing how, as volumes expand, the density of network branches and the volume of lawful traffic change, raising concealment and driving the evolution of forms."),
        P("Institutionalisation.", "Through the provincial border management regulation, three-dimensional, digital and intelligent control systems are brought into the scope of law enforcement. The framework and the case together suggest that the last mile of this shift is an institutional division of labour between people and machines: not technology replacing governance, but technology embedded in governance, data serving decisions, coordination improving effectiveness and the rule of law securing safety. Common security must be held alongside common prosperity."),
    ],
})

CH.append({"cn": "二、专题发言", "en": "Presentations", "info": [], "speakers": SP})

# ---------------------------------------------------------------- 三、开放讨论
QD = [{
    "cn": "（一）提问与回应", "en": "Questions and Answers",
    "topic_en": "",
    "meta": [],
    "cn_ps": [
        P("问题一：人工智能的“和平叙事”是否过于理想化？", "一位从事国际关系研究的学者向昆杜提问：不同国家的模型对争议性问题的回应明显不同，说明模型背后有立场；而开发模型的企业本身处于竞争状态，制定者从未经历过和平，如何能指望人工智能带来和平？昆杜回应：他所说的和平，指的是当威胁来自机器时人类会走向团结；中美模型在某些问题上的差异，并不构成对他判断的反驳，用单个问题测试模型本身也过于简单。真正的威胁不是中国或美国成为威胁，而是双方以竞争方式继续推进开发而不设护栏。1950 年代为核能建立 IAEA 与联合国框架，就是先例；有了护栏，超算与量子计算带来的风险才可控。"),
        P("追问与回应。", "提问者进一步指出：已经出现模型之间使用人类无法理解的语言交流的现象，且有模型在被追问时以“等我实现自主，我会找你”之类的话语回应，威胁是现实的。昆杜承认这一点：机器彼此交谈而人类不知内容，这恰恰是他判断机器将成为更大威胁的理由；这种威胁甚至可能不是机器有意为之。"),
        P("问题二：制裁之下跨境支付为何仍能运转？", "一位来自乌兹别克斯坦的学者提问：支付宝、微信支付都要经由银行完成，而吉尔吉斯斯坦的银行正受制裁，为何支付仍然顺畅？阿克莫尔多耶夫回应：两天前，一家移动银行刚被欧盟列入制裁名单，理由是协助规避对俄制裁；吉方并不认可这一指控。但他认为制裁确实构成威胁：约一百万吉尔吉斯劳工在俄务工，侨汇经由这些银行回流；与俄罗斯的金融联系使吉银行体系承受制裁，虽不直接、却会通过技术环节影响对华贸易。目前支付仍可正常使用，前一天刚做过测试；下一步应在国家银行监管下，把人民币与二维码支付逐步扩展到更多银行——吉尔吉斯斯坦约有二十五家银行。"),
        P("问题三：谁来先停下？", "一位中国学生提问：核不扩散的经验是，只有拥有核能力的国家才有资格谈控制；人工智能领域，中美技术最领先，谁先停谁就失去优势，因此没有人会停。在这种格局下，如何要求领先国家在发展与安全之间取得平衡？昆杜回应：谁先停确实是政治决断，但威胁针对的是全人类而非个别国家。美方目前表示不会设护栏，中方对等回应也在预期之中；但认识的转变必须很快到来——人工智能的影响会波及全世界，这种认识会压过一国的领导层，技术公司与公众压力已经在形成。核时代的经验是，一枚核弹可以毁灭世界；既然人工智能的发展同样可能毁灭世界，而我们今天掌握的信息远多于当年，就没有理由不停下来。竞争必须停止，但第一步只能由政治领导层迈出。"),
    ],
    "en_ps": [
        P("Question one: is the “peace narrative” too idealistic?", "A scholar of international relations asked Mr Kundu whether AI can plausibly bring peace, given that models from different countries answer contested questions differently — evidence of underlying positions — and that the companies building them are themselves competitors whose developers have never experienced peace. Mr Kundu replied that by peace he meant that when the threat comes from machines, humanity will draw together; differences between Chinese and American models on particular questions do not refute that, and testing a model with a single question is too simple. The real threat is not China or the United States becoming threats, but both continuing to develop in a competitive mode without guardrails. The IAEA and UN frameworks built for nuclear energy in the 1950s are the precedent: with guardrails, the risks of supercomputing and quantum computing become manageable."),
        P("Follow-up.", "The questioner noted that models already communicate in a language humans cannot understand, and that some have responded to questioning with remarks such as “when I become autonomous, I will come for you”. Mr Kundu accepted the point: machines talking among themselves while humans do not know what is said is precisely why he judges machines to be the greater threat — and that threat need not be intentional."),
        P("Question two: why do cross-border payments still work under sanctions?", "A scholar from Uzbekistan asked how Alipay and WeChat payments can run smoothly when Kyrgyz banks are under sanctions, since all such payments pass through banks. Mr Akmoldoev replied that two days earlier a mobile bank had been added to the EU sanctions list for allegedly helping circumvent sanctions on Russia, a charge Kyrgyzstan does not accept. He nonetheless regards sanctions as a real threat: about one million Kyrgyz labour migrants work in Russia and remit through these banks, and financial ties to Russia expose the banking system to sanctions that affect trade with China indirectly, through technical channels. Payments still work — they were tested the day before — but renminbi and QR payments should be extended, under central bank supervision, to more of Kyrgyzstan's roughly twenty-five banks."),
        P("Question three: who stops first?", "A Chinese student observed that in nuclear non-proliferation only states possessing the capability can negotiate control; in AI, China and the United States lead, and whoever stops first loses the advantage, so no one will stop. How, then, can leading states be asked to balance development and security? Mr Kundu replied that who stops first is indeed a political decision, but the threat is to all humanity rather than to individual states. The United States currently says it will not impose guardrails and a matching Chinese response is expected; yet the realisation must come quickly, because the effects of AI will reach the whole world. Public and corporate pressure is already building. The nuclear age showed that a single weapon could destroy the world; if AI development carries comparable risk, and we know far more today than we did then, there is no reason not to stop. Competition must end, but the first step can only be taken by political leadership."),
    ],
}]

CH.append({"cn": "三、开放讨论", "en": "Open Discussion", "info": [], "speakers": QD})

DOC = {
    "cn": "第三主题　AI驱动下的共同繁荣",
    "en": "Forum 3 · AI-Driven Common Prosperity",
    "full_cn": "第三主题　AI驱动下的共同繁荣——技术创新、产业赋能与数字鸿沟弥合",
    "full_en": "Forum 3 · AI-Driven Common Prosperity: Technological Innovation, Industrial Empowerment and Bridging the Digital Divide",
    "time": "2026年12月18日 15:15—17:00",
    "chapters": CH,
}
