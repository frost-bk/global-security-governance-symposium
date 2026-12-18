# -*- coding: utf-8 -*-
"""第四主题 + 闭幕式（中英对照），供 docx 与站点共用。"""

def P(lead, text):
    return {"lead": lead, "text": text}

CH = []

# ---------------------------------------------------------------- 一、主持人开场
CH.append({
    "cn": "一、主持人开场",
    "en": "Opening by the Chair",
    "info": [
        {"kc": "主持人", "ke": "Chair", "vc": "余杰新　She Jiexin",
         "ve": "西南政法大学白昃战略研究院副院长、副研究员"},
        {"kc": "时间", "ke": "Time", "vc": "2026年12月18日 16:35—17:45", "ve": "16:35–17:45, 18 December 2026"},
        {"kc": "地点", "ke": "Venue", "vc": "重庆嘉泊汀酒店 三楼嘉禧厅", "ve": "Jiaxi Hall (3rd Floor), Jabertin Hotel, Chongqing"},
    ],
    "speakers": [
        {
            "cn": "（一）余杰新", "en": "She Jiexin", "topic_en": "Opening Remarks",
            "meta": [],
            "cn_ps": [
                P("问题背景。", "人工智能技术迅速发展，正在重塑全球政治经济秩序；但全球科技与规则体系存在明显的南北失衡。全球南方国家既是人工智能发展的潜在力量，又面临算法霸权、数字鸿沟与规则制定权被边缘化的现实挑战。如何打破技术垄断、推动构建更加公正包容的全球人工智能治理体系，提升发展中国家的参与度、诉求表达与话语权，是摆在面前的重要议题。"),
                P("议程安排。", "本场邀请来自中国、哈萨克斯坦、英国、印度尼西亚和巴基斯坦的六位专家学者，围绕这一主题展开研讨。由于前面几个主题已经超时，请每位发言人严格控制在十分钟之内，若能提前一两分钟更好。"),
                P("首位发言。", "全球南方的安全治理是实现可持续发展的重要基石。非洲作为全球南方的重要组成力量，其公共安全治理及中非合作经验，对于理解南方国家的安全诉求具有重要意义。第一位发言的是西北政法大学非洲研究院教授张金平先生，题目是《非洲公共安全治理及中非合作》。"),
            ],
            "en_ps": [
                P("Background.", "Artificial intelligence is developing rapidly and reshaping the global political and economic order, yet the global system of technology and rules shows a marked North-South imbalance. The countries of the Global South are at once a potential force in AI development and exposed to algorithmic dominance, the digital divide and marginalisation in rule-making. How to break technological monopoly, build a fairer and more inclusive system of global AI governance, and strengthen the participation, voice and discursive power of developing countries is the question before us."),
                P("Arrangements.", "Six scholars from China, Kazakhstan, the United Kingdom, Indonesia and Pakistan will speak to this theme. As earlier sessions have run over time, each speaker is asked to keep strictly within ten minutes, and one or two minutes earlier would be even better."),
                P("First speaker.", "Security governance in the Global South is a cornerstone of sustainable development. Africa, as a major part of the Global South, offers experience in public security governance and in China-Africa cooperation that matters for understanding the security demands of the South. The first speaker is Professor Zhang Jinping of the Institute of African Studies, Northwest University of Political Science and Law, on “African Public Security Governance and China-Africa Cooperation”."),
            ],
        },
    ],
})

SP = []

# 1 张金平
SP.append({
    "cn": "（一）张金平", "en": "Zhang Jinping",
    "topic_en": "African Public Security Governance and China-Africa Cooperation",
    "meta": [
        {"kc": "职务", "ke": "Position", "vc": "西北政法大学非洲研究院教授",
         "ve": "Professor, Institute of African Studies, Northwest University of Political Science and Law"},
        {"kc": "题目", "ke": "Topic", "vc": "非洲公共安全治理及中非合作",
         "ve": "African Public Security Governance and China-Africa Cooperation"},
    ],
    "cn_ps": [
        P("切入角度。", "非洲的公共安全，是人工智能治理中一个特殊的地区，也是一个特殊的领域。他分三个部分展开：公共安全领域的特殊性、中非公共安全合作的特征，以及公共安全这一概念本身。"),
        P("四重公共性。", "从文件和学术文献中可以归纳出公共安全的四重公共性。一是自然界的公共性，即人类与自然打交道，自然灾害的防控是其中典型。二是生物的公共性，人作为生物的一部分，与生物环境、微生物环境相关联。三是设施的公共性，人工智能社会化普及之后成为社会设施的一部分，网络、飞机、水库、机场都属于此类。四是我们聚集的公共空间，如宾馆、商场。"),
        P("非洲的三个层面。", "这四个领域的公共安全在非洲表现为三个层面。首先是国家层面：非洲每一个国家的公共安全治理问题都非常突出，人工智能出现之后，许多发展中国家的社会治理与公共安全治理面临新的挑战，原有的治理已经拉开鸿沟。在人工智能环境下，公共安全治理究竟是消除鸿沟，还是扩大鸿沟，国家是最重要的一环。"),
        P("次区域与全球层面。", "其次是次区域层面，例如西非地区自去年起出现重大叛乱，叛乱分子与暴恐分子结合，在布基纳法索又与犯罪分子结合。他们是否使用人工智能？其水平与法国在非洲反恐打击叛乱时使用人工智能的水平是否相当？第三是全球层面，美国的 AI 企业进入非洲之后，可能拥有很多分布与很多权利。人工智能在公共安全治理中，既凸显了原有困境，也提供了新的机遇；这种机遇与困难在不同领域、乃至四个公共性领域内部，侧重点也不相同。"),
        P("中国的两项优势。", "在合作领域，中国具有某种优势。第一是历史优势：自二十世纪六十年代起的卫生合作一直持续至今，成为中非合作的品牌，并在 2014 年以及疫情期间得到巩固。第二是理念优势：许多外国专家强调命运共同体，而共同体与公共安全的公共特征高度契合，公共与共同之间具有必然联系。我们的治理合作方向，也正走向公共治理技术的应用。"),
        P("概念主张。", "最后是一个概念上的主张：公共安全可以补充、乃至超越非传统安全。公共安全强调国家治理，特别是人的公共安全性；非传统安全则特别强调人的安全。在人的安全方面，公共安全治理与非传统安全治理形成互补。"),
    ],
    "en_ps": [
        P("Angle.", "Public security in Africa is a distinctive region and a distinctive field within AI governance. He develops three parts: the particularity of the field; the features of China-Africa public security cooperation; and the concept of public security itself."),
        P("Four dimensions of the public.", "Documents and scholarship suggest four dimensions. First, the publicness of nature: human dealings with the natural environment, of which disaster prevention and relief is typical. Second, biological publicness: humans as part of the living world, bound up with biological and microbial environments. Third, the publicness of facilities: once AI is socially diffused it becomes part of social infrastructure, as networks, aircraft, reservoirs and airports already are. Fourth, the public spaces in which we gather, such as hotels and shopping malls."),
        P("Three levels in Africa.", "In Africa these four domains present at three levels. First, the national level: public security governance is a pressing problem in every African state, and with the arrival of AI many developing countries face new challenges in social and public security governance, with the previous governance gap now widened. Under AI, will public security governance close that gap or widen it? The state is the decisive link."),
        P("Sub-regional and global levels.", "Second, the sub-regional level: in West Africa since last year major insurgencies have merged with terrorist violence, and in Burkina Faso with criminal networks. Do they use AI? Is their level comparable to the AI France uses in counter-insurgency in Africa? Third, the global level: US AI firms entering Africa may hold extensive distribution and extensive rights. AI in public security governance thus both sharpens old difficulties and opens new opportunities, with different emphases across domains and even within the four dimensions."),
        P("Two Chinese advantages.", "In cooperation China has certain advantages. The first is historical: health cooperation from the 1960s has continued to the present and become a hallmark of China-Africa cooperation, consolidated in 2014 and again during the pandemic. The second is conceptual: many foreign experts emphasise a community with a shared future, and community resonates with the public character of public security, since the public and the common are necessarily linked. Our cooperation is also moving towards the application of public governance technologies."),
        P("A conceptual claim.", "Finally, a conceptual claim: public security can supplement and even go beyond non-traditional security. Public security stresses state governance and, in particular, the public security of persons; non-traditional security stresses human security. On human security the two are complementary."),
    ],
})

# 2 卓拉达斯别科娃
SP.append({
    "cn": "（二）阿克博塔·卓拉达斯别科娃", "en": "Akbota Zholdasbekova",
    "topic_en": "AI Governance and Cultural Sovereignty in the Global South: Kazakhstan's Participation, Aspirations, and Discursive Power",
    "meta": [
        {"kc": "职务", "ke": "Position", "vc": "哈萨克斯坦 L.N. 古米廖夫欧亚国立大学地区研究系教授",
         "ve": "Professor, Department of Regional Studies, L.N. Gumilyov Eurasian National University, Kazakhstan"},
        {"kc": "题目", "ke": "Topic", "vc": "全球南方的AI治理与文化主权：哈萨克斯坦的参与、诉求与话语权力",
         "ve": "AI Governance and Cultural Sovereignty in the Global South: Kazakhstan's Participation, Aspirations, and Discursive Power"},
    ],
    "cn_ps": [
        P("提问方式。", "讨论人工智能时，人们通常谈技术进步、经济机遇与监管挑战。作为区域研究学者，她选择另一个角度：谁有权界定全球人工智能治理的原则？谁的语言、文化经验与知识体系被代表？像哈萨克斯坦这样的国家，有多大机会影响正在形成的国际规则？"),
        P("结构性不平等。", "她的研究显示，全球人工智能治理在结构上并不平等。拥有先进技术基础设施、研究实验室与算力的国家，同时享有相当大的议程设定权；发展中国家即便参与了国际论坛，也未必能影响其产出。这一区别引出“话语权”概念：提出概念、设定优先次序、给出解释，并使这些内容随后进入国际政策文件与监管实践的能力。"),
        P("哈萨克斯坦的案例。", "哈萨克斯坦的情况颇具意味：数字公共服务较为发达，通过了 2024 至 2029 年人工智能发展构想，并于 2025 年 11 月颁布国家人工智能法；各大学普遍开放人工智能在教学、研究与治理中的免费使用。但哈萨克斯坦仍然依赖主要在本国之外开发的技术基础设施与系统。她主张，哈萨克斯坦的国际贡献应通过区域、语言与文化经验来衡量，而不是通过能否在技术上与美中相比来衡量。"),
        P("语言的经验。", "她举了一个具体的经验：直到去年，在讨论全球性议题时，人工智能还能给出相当的信息；但涉及本国科学、哈萨克语时，系统很难区分语音，反复追问“是婴儿在说话吗”。这引出“文化智慧”的概念，即社会参与数字化转型、同时保有对自身语言、历史、价值与集体知识之表达与解释权的能力。一个人工智能系统可能在英语上表现优异，却无法理解哈萨克语的历史术语、地方表达与文化特定含义。"),
        P("从语言到制度。", "当这种不平等进入教育与公共行政，语言问题就变成制度问题。她以塔拉兹为例：这座城市曾是丝绸之路上的知识中心之一，几个世纪以来知识、语言、技术与文化传统在此流转交汇。今天，她的大学正在建设国际学术网络、数字教育实践与创新倡议；穆罕默德·海达尔·杜拉蒂的历史遗产、南哈萨克斯坦的区域口头传统与文化记忆，都是应当在数字环境中获得有意义呈现的知识资源。问题在于：我们只是使用别处开发的技术，还是参与决定这些技术如何呈现我们的知识。"),
        P("对华合作的标准。", "她研究的另一维度是对华合作。中国提出的全球人工智能治理倡议强调主权平等、能力建设与发展中国家的更大参与。与中国的合作在技术基础设施、研究、教育与产业现代化方面提供了机会；但这种合作的成效，应以它留下了什么来衡量：本国的专业能力、独立评估能力，以及自主作出技术与监管选择的能力。同样的标准也应适用于与任何技术强国的合作。她在印度的学术经验显示，与印度大学的合作带来了学术流动、联合研究与机构伙伴关系，能够形成持久的知识联结。"),
        P("三条路径。", "从参与到规则塑造，她设想三个相互关联的方向。第一，形成可被识别的国际立场，强调语言包容、文化代表、负责任的数据治理与知识获取的平等。第二，大学发展跨学科研究与独立评估项目，语言学家、历史学家、区域专家、计算机科学家与法律学者共同在实际的文化与制度环境中评估人工智能系统。第三，区域合作强化集体参与国际标准制定的能力，共享语言资源、研究网络与评估规程可以提供现实基础。"),
        P("结论。", "哈萨克斯坦不能声称代表整个全球南方；但作为一个处于不同技术与监管中心之间的多语言中亚国家，它可以由自身经验出发提出主张。在此语境下，主权不意味着技术孤立，而是理解相互依赖、谈判伙伴关系、独立评估技术并保有选择自由的实际能力。包容性人工智能治理的未来，取决于发展中国家能否成为知识概念与监管原则的生产者；对哈萨克斯坦而言，机会在于把文化多样性、区域经验与学术潜力转化为对全球人工智能治理的独特贡献。"),
    ],
    "en_ps": [
        P("The question.", "Discussion of AI usually turns on technological progress, economic opportunity and regulatory challenge. As a scholar of regional studies she takes a different angle: who has the authority to define the principles of global AI governance? Whose languages, cultural experiences and systems of knowledge are represented? What opportunities do countries such as Kazakhstan have to influence the emerging international rules?"),
        P("Structural inequality.", "Her research shows that global AI governance remains structurally unequal. States with advanced technological infrastructure, research laboratories and computational resources also enjoy considerable agenda-setting power; for developing countries, participation in international forums does not necessarily translate into influence over outcomes. That distinction yields the concept of discursive power: the ability to introduce concepts, priorities and interpretations that subsequently become part of international policy documents and regulatory practice."),
        P("The Kazakh case.", "Kazakhstan is an interesting case. It has developed advanced digital public services, adopted an AI development concept for 2024–2029, and enacted a national law on artificial intelligence in November 2025; every university now offers free access to AI in teaching, research and governance. Yet Kazakhstan remains dependent on technological infrastructures and systems developed predominantly outside the country. She argues that Kazakhstan's international contribution should be assessed through regional, linguistic and cultural experience rather than through its capacity to compete technologically with the United States or China."),
        P("The experience of language.", "She offers a concrete experience. Until last year, AI could supply reasonable information on global questions; but on national science and the Kazakh language it struggled to distinguish speech, repeatedly asking whether a baby was speaking. Hence cultural savvy: the capacity of a society to participate in digital transformation while retaining authority over the representation and interpretation of its languages, histories, values and collective knowledge. An AI system may perform exceptionally well in English while failing to understand Kazakh historical terminology, regional expressions and culturally specific meanings."),
        P("From language to institutions.", "Once such inequality enters education and public administration, linguistic inequality becomes an institutional problem. She takes Taraz, one of the Silk Road's centres of knowledge for centuries, where knowledge, languages, technologies and cultural traditions circulated and interacted. Today her university is building international academic networks, digital educational practice and innovation initiatives; the legacy of Muhammad Haidar Dulati, the regional oral tradition and the cultural memory of southern Kazakhstan are intellectual resources that deserve meaningful representation in the digital environment. The question is whether we simply use technologies developed elsewhere, or participate in determining how those technologies represent our knowledge."),
        P("Criteria for cooperation with China.", "A further dimension of her research is cooperation with China. China's Global AI Governance Initiative emphasises sovereign equality, capacity building and greater participation by developing countries. Cooperation with China offers opportunities in technological infrastructure, research, education and industrial modernisation; but its effectiveness should be measured by what it leaves behind — domestic expertise, independent evaluation capacity, and the ability to make autonomous technological and regulatory choices. The same criteria should apply to cooperation with any technological power. Her academic experience in India suggests that cooperation with Indian universities brought academic mobility, joint research and institutional partnerships capable of creating lasting intellectual connections."),
        P("Three directions.", "Moving from participation to norm shaping, she envisages three interconnected directions. First, articulate a recognisable international position emphasising linguistic inclusion, cultural representation, responsible data stewardship and equitable access to technological knowledge. Second, universities should develop interdisciplinary research and independent evaluation programmes, in which linguists, historians, regional specialists, computer scientists and legal scholars assess AI systems within their actual cultural and institutional environment. Third, regional cooperation should strengthen collective capacity to participate in international standard setting, with shared linguistic resources, research networks and evaluation protocols as a practical foundation."),
        P("Conclusion.", "Kazakhstan cannot claim to represent the entire Global South; but as a multilingual Central Asian state situated between different technological and regulatory centres, it can speak from its own experience. Sovereignty in this context does not imply technological isolation; it describes the practical capacity to understand interdependencies, negotiate partnerships, evaluate technologies independently and retain freedom of choice. The future of inclusive AI governance depends on whether developing countries can become producers of knowledge, concepts and regulatory principles; for Kazakhstan the opportunity lies in turning cultural diversity, regional experience and academic potential into a distinctive contribution."),
    ],
})

# 3 肖忠意
SP.append({
    "cn": "（三）肖忠意", "en": "Xiao Zhongyi",
    "topic_en": "Algorithmic Dominance and Imbalanced Intelligent Order: Realistic Challenges in the Development of Artificial Intelligence in the Global South",
    "meta": [
        {"kc": "职务", "ke": "Position", "vc": "西南政法大学商学院教授",
         "ve": "Professor, School of Business, Southwest University of Political Science and Law"},
        {"kc": "题目", "ke": "Topic", "vc": "算法霸权与失衡的智能秩序：全球南方人工智能发展的现实挑战",
         "ve": "Algorithmic Dominance and Imbalanced Intelligent Order: Realistic Challenges in the Development of Artificial Intelligence in the Global South"},
    ],
    "cn_ps": [
        P("量级。", "人工智能正从一般数字工具演变为支撑经济运行、公共服务与战略竞争的基础性技术。联合国贸发会议预计，2033 年全球人工智能市场规模将达到 4.8 万亿美元，约相当于德国的经济总量。但这一市场由一百多家平台公司主导，主要集中在美中两国，市场扩张与研发资源集中并行。"),
        P("安全含义。", "各国都已意识到，人工智能安全不只是模型是否先进的问题，更重要的是：当供应中断、算法出错、规则变化时，国家的关键活动能否保持连续、可控、可追责。这已成为全球性的普遍问题。算法霸权命题的安全意义在于，少数主体掌握关键模型、算力平台与芯片以及相关评价标准，能够单方面改变供应与服务条件，而使用方缺乏独立验证与有效替代——尤其是“有效替代”，这是南方国家普遍面临的挑战，也是我们对经济运行与市场救济能力的短板。"),
        P("风险如何转化。", "因此，只有当市场集中与信息不对称、高退出成本、责任缺口相结合，才会转化为可支配的风险。全球算法不平等，主要指不同国家、语言群体与社会阶层在数据生产、算力获取、模型研发等方面的系统性差距；它不仅表现为有没有芯片，也表现为有没有可用的模型与训练能力。全球南方内部也在出现分层与裂变：既包括具备模型供给能力的国家，也包括高度依赖外部服务的国家。因此安全分析不能只关注技术领域，还要关注资源与算力的分配，以及南北之间在算法算力上的均衡发展。"),
        P("第一个维度：创新资源与算力。", "世界银行 2025 年报告显示，高收入国家占全球人工智能创业企业的 85%，获得全球人工智能风险投资的 91%。斯坦福大学的研究显示，全球算力约相当于 1700 万块 H100 芯片，其中 60% 来自英伟达，而台积电制造了几乎所有领先的人工智能芯片。有研究机构估计，2024 年全球云算力收入中仅 3% 落在发展中国家。对南方国家而言，维持人工智能运行的算力替代品与本土化，将成为重要的制约因素。"),
        P("第二个维度：基础设施与能源。", "2025 年高收入国家占全球数据中心容量的 27%，中等收入国家占 23%，低收入国家不足 0.1%，差距极大。国际能源署预测，2030 年全球数据中心用电量将达到 945 太瓦时，高于一些发达国家的发电量；人工智能数据中心的用电量还将增至原来的四倍。在南方国家普遍面临能源缺口的背景下，这会进一步拉大人工智能领域的差距。"),
        P("第三、四个维度：数据与使用能力。", "在数据与知识代表方面，英语约占全球的一半，而大量使用人口的语言属于中低收入国家；这使我们在模型应用与语言分析上遇到诸多障碍，数据主权也面临巨大挑战。在使用能力方面，以 ChatGPT 为例，高收入国家的访问量是低收入国家的五十倍，应用层面的差距同样明显。"),
        P("第五个维度：规则参与。", "全球有 118 个国家未参与人工智能治理的讨论，其中绝大部分来自南方国家。从规则层面看，这对我们的发展构成潜在威胁。"),
        P("五条建议。", "第一，加强南方国家之间的多边讨论与双边沟通，建立基于场景与依赖关系的分级评估制度，围绕芯片、算力、平台、模型、数据与应用绘制关键系统依赖图谱，识别并避免单一供应商带来的阻碍。第二，把连续运行与退出能力写入公共人工智能应用场景的采购要求。第三，南方国家在人工智能应用上形成合作机制，统筹自主创新、开放合作与能源保障。第四，在数据主权领域加强国家合作，推出适合南方国家特点的数据治理、独立评测与安全事件应对机制。第五，把国际参与导向集体安全保障能力的提升，建立以南方主体为主导的安全自主性评价机制。"),
    ],
    "en_ps": [
        P("Scale.", "AI is evolving from a general digital tool into foundational technology supporting economic operation, public services and strategic competition. UNCTAD projects that the global AI market will reach USD 4.8 trillion by 2033, roughly the size of Germany's economy. Yet that market is dominated by just over a hundred platform companies, concentrated in the United States and China, with market expansion and the concentration of R&D resources proceeding together."),
        P("The security dimension.", "All states now recognise that AI security is not only a question of how advanced a model is, but of whether a country's critical activities can remain continuous, controllable and accountable when supply is interrupted, algorithms err or rules change. This has become a universal problem. The security significance of algorithmic dominance lies in this: a small number of actors control key models, computing platforms, chips and evaluation standards, and can unilaterally alter supply and service conditions, while users lack independent verification and effective alternatives — effective substitution being the challenge the South faces everywhere, and a weak point in our capacity to safeguard the economy and the market."),
        P("How risk becomes actionable.", "Market concentration translates into actionable risk only when combined with information asymmetry, high exit costs and accountability gaps. Global algorithmic inequality refers to systematic disparities between countries, language communities and social strata in data production, access to computing power and model development; it is visible not only in whether one has chips, but in whether one has usable models and training capacity. Stratification is appearing within the Global South itself, between states with model supply capacity and those highly dependent on external services. Security analysis must therefore look beyond technology to the distribution of resources and computing power, and to balanced development between North and South."),
        P("First dimension: innovation resources and compute.", "A 2025 World Bank report shows high-income countries account for 85 per cent of global AI startups and 91 per cent of global AI venture capital. Stanford research puts global compute at roughly 17 million H100-equivalent chips, 60 per cent from Nvidia, with TSMC manufacturing almost all leading AI chips. One research group estimates that only 3 per cent of global cloud computing revenue in 2024 accrued to developing countries. For the South, domestic substitutes for the computing that runs AI become a critical constraint."),
        P("Second dimension: infrastructure and energy.", "In 2025 high-income countries held 27 per cent of global data centre capacity, middle-income countries 23 per cent, and low-income countries less than 0.1 per cent — an enormous gap. The IEA projects global data centre electricity use of 945 TWh by 2030, above the generation of some developed economies, with AI data centre demand rising fourfold. Against the energy deficits the South already faces, this widens the AI gap further."),
        P("Third and fourth dimensions: data and usability.", "On data and knowledge representation, English accounts for roughly half of the global total while many linguistic communities are in low- and middle-income countries, which creates obstacles in model application and language analysis and poses serious challenges to data sovereignty. On usability, measured by ChatGPT visits, high-income countries record fifty times the traffic of low-income countries."),
        P("Fifth dimension: participation in rules.", "Some 118 countries remain outside discussions of AI governance, the great majority from the South. At the level of rules, this is a latent threat to development."),
        P("Five proposals.", "First, strengthen multilateral discussion among Southern states and bilateral communication between them; build a scenario-based, dependency-based tiered assessment system; map critical system dependencies across chips, compute, platforms, models, data and applications, and identify and avoid the obstacles created by single suppliers. Second, write continuity of operation and exit capability into procurement requirements for public AI applications. Third, form a cooperation mechanism among Southern states to coordinate independent innovation, open cooperation and energy security. Fourth, strengthen cooperation on data sovereignty and develop data governance, independent evaluation and security incident response suited to Southern conditions. Fifth, orient international participation towards collective security capacity, and build a Southern-led mechanism for evaluating security autonomy."),
    ],
})

# 4 戴安娜
SP.append({
    "cn": "（四）戴安娜·托伊姆贝克", "en": "Diana Toimbek",
    "topic_en": "Reframing Global Governance through China's Lens: China-Kazakhstan Relations in the Making of Eurasian Cooperation",
    "meta": [
        {"kc": "职务", "ke": "Position", "vc": "英国阿尔斯特大学应用社会与政治科学学院助理教授",
         "ve": "Assistant Professor, School of Applied Social and Policy Sciences, Ulster University, UK"},
        {"kc": "题目", "ke": "Topic", "vc": "通过中国视角重塑全球治理：中哈关系与欧亚合作的构建",
         "ve": "Reframing Global Governance through China's Lens: China-Kazakhstan Relations in the Making of Eurasian Cooperation"},
    ],
    "cn_ps": [
        P("问题意识。", "她刚从机场赶到会场，感谢主办方。她要谈的是以中国为视角看全球治理，以及中哈关系与欧亚合作的构建。这个题目看似平常，却有不同寻常之处：全球治理的形态正在我们眼前发生变化，而变化的一个重要来源，是中国作为一个新兴全球力量所推动的合作方式。"),
        P("两种合作逻辑。", "几十年前、乃至几个世纪前，全球治理多由国家主导的战后合作形成，主要出于政治与军事考虑，并常带有殖民或帝国遗产的纽带。而中国推动合作的方式是非约束性的、不干涉的、尊重主权的：不干涉内政，不附加条件，同时追求务实的经济目标。"),
        P("哈萨克斯坦的位置。", "从哈萨克斯坦的角度看，国际关系中所谓“追随强者”（bandwagoning）的逻辑是：一旦选边，就要接受该强国的理念与政治意愿。但哈萨克斯坦的案例并非如此：它在大国之间进行平衡，同时追随本国利益。首任总统提出的“多向量”外交即此意——我们不是任何人的朋友，也不是任何人的敌人。国际关系学对此有不同称呼：均势、复杂平衡、对冲，不论叫什么，这种平衡在人工智能领域同样体现。在此之前，上海合作组织、“一带一路”也是如此：由中国政府推动，但以符合本国目的的方式落地。"),
        P("中国的框架与哈萨克斯坦的回应。", "中国的治理倡议主要通过“命运共同体”概念展开，包含全球发展、安全、文明、治理四大倡议，如今又加入人工智能，形成全球人工智能发展、安全、文明、治理的框架。中国的各项发展倡议、改革与政策，都在这一外交政策框架下成形。而在哈萨克斯坦，人工智能法的要义是：人的主体性必须居于人工智能发展的中心；政府的官方立场是，任何国家都不应凭借人工智能发展的优势，最终将其作为政治施压的工具。"),
        P("多向量的三个载体。", "在世界秩序的变化可能超出我们预期的背景下，哈萨克斯坦力图以多向量外交保持与人工智能发展的连接。多向量通过制度、技术与战略三个载体体现。技术层面，哈萨克斯坦与中国签署了大量协议，近期约十七项，涉及数十亿美元，并与阿里巴巴等企业建立直接联系；中国人工智能公司在哈萨克斯坦也设有机构。"),
        P("中等强国的处境。", "当然，作为中等强国，哈萨克斯坦在人工智能发展与融合方面面临诸多挑战。此前讨论多集中于大国竞争，但许多中等强国正被夹在大国利益之间，主要风险是依赖风险。当面对一个巨大的经济体形成不对称时，就不得不选边站。此外还有规则缺口：并非所有国家都在就人工智能的开发与管理立法。"),
        P("对冲的极限。", "对冲至今仍在持续。据她最近查证，哈萨克斯坦是世界上唯一同时加入中国支持的世界人工智能组织与美国主导的人工智能发展组织的国家，也是唯一同时追随中美人工智能发展的国家。但另一个问题在于：实施与管理人工智能发展，需要有能力的公民社会与公共行政。她目前的研究正是考察这一领域的专业能力与制度能力，调研地点包括英国贝尔法斯特、哈萨克斯坦与中国江苏。"),
    ],
    "en_ps": [
        P("The question.", "Arriving straight from the airport, she thanked the organisers. Her subject is global governance seen through China, and the making of China-Kazakhstan relations and Eurasian cooperation. The topic looks ordinary but is not: the form of global governance is shifting before our eyes, and one source of that shift is the mode of cooperation advanced by China as an emerging global power."),
        P("Two logics of cooperation.", "Decades and even centuries ago, global governance was largely formed through state-led post-war cooperation, driven mainly by political and military considerations and often carrying colonial or imperial legacies. China's mode of cooperation is non-binding, non-interfering and sovereignty-respecting: no interference in internal affairs, no conditionality, alongside pragmatic economic goals."),
        P("Kazakhstan's position.", "From Kazakhstan's point of view, the logic of bandwagoning holds that once you side with a great power you accept its ideas and political will. Kazakhstan's case suggests otherwise: it balances between great powers while following its national interest. The first president's doctrine of multi-vector diplomacy expresses this — we are not friends of anyone, and not enemies of anyone. International relations calls this balance of power, complex balancing or hedging; whatever the label, the balancing shows in AI as well. Before AI it was the Shanghai Cooperation Organisation and the Belt and Road: Chinese-initiated, but implemented in ways that served national purposes."),
        P("China's framework and Kazakhstan's response.", "China's governance initiatives run through the concept of a community with a shared future, with four strands — development, security, civilisation and governance — to which AI has now been added, yielding global AI development, security, civilisation and governance initiatives. All Chinese development initiatives, reforms and policies take shape within that foreign policy framework. In Kazakhstan, the core of the AI law is that human agency must remain at the centre of AI development, and the government's official position is that no country should use a privileged position in AI development to exert political pressure."),
        P("Three vehicles of multi-vectorism.", "As the world order changes in ways we may not anticipate, Kazakhstan seeks to stay connected to AI development through multi-vector policy, expressed through institutions, technology and strategy. On technology, Kazakhstan has signed numerous agreements with China — around seventeen recently, worth billions of US dollars — and has direct links with Alibaba and others; Chinese AI companies maintain offices in Kazakhstan."),
        P("The position of middle powers.", "As a middle power, Kazakhstan faces many challenges in AI development and integration. Earlier discussion focused on great power rivalry, but many middle powers are squeezed between great power interests, and the principal risk is dependency. Facing asymmetry with a huge economy, one is expected to take a stance. There is also a rules gap: not all countries are legislating on the development and management of AI."),
        P("The limits of hedging.", "Hedging continues. On her latest check, Kazakhstan is the only country in the world that belongs both to the China-supported World AI Organization and to the US-led AI development organisation, and the only one following both Chinese and American AI development. Yet another problem arises: implementing and managing AI development requires a capable civil society and public administration. Her current research examines professional competence and institutional capacity in this field in Belfast, Kazakhstan and Jiangsu Province in China."),
    ],
})

# 5 苏普里扬托
SP.append({
    "cn": "（五）里斯蒂安·阿特里安迪·苏普里扬托", "en": "Ristian Atriandi Supriyanto",
    "topic_en": "AI and Maritime Security Governance",
    "meta": [
        {"kc": "职务", "ke": "Position", "vc": "印度尼西亚大学社会与政治科学学院国际关系讲师；印度尼西亚大学东盟研究中心研究员",
         "ve": "Lecturer in International Relations, Faculty of Social and Political Sciences, Universitas Indonesia; Researcher, ASEAN Study Center, Universitas Indonesia"},
        {"kc": "题目", "ke": "Topic", "vc": "人工智能与海上安全治理",
         "ve": "AI and Maritime Security Governance"},
    ],
    "cn_ps": [
        P("问题设定。", "这是他第二次在本届研讨会发言，题目与前几位不同：聚焦国际关系中一个日益交汇的领域——人工智能与全球海上安全治理。他要回答三个问题：为什么人工智能在海上已成为一种运行上的必需？国家与区域联盟如何借助它开展国际合作？为什么政治、法律与制度壁垒仍在拖慢人工智能的采用，在印太地区尤其如此？"),
        P("何为海上安全治理。", "海上安全治理不是海战，也不是单方面的海洋控制，而是多层次的体系：以《联合国海洋法公约》与国际海事组织为基础的国际法，辅以正式制度、非正式规范与多元主体实践，用以维持海上良好秩序，应对从地缘摩擦、关键基础设施破坏到海盗、走私与非法捕捞等相互关联的威胁。治理不是一套静态规则，而通过协调而非自上而下的控制运作，天然涉及公私两部门，是持续互动而非单一正式等级。把人工智能置于全球治理与海上安全的交汇点，意味着私人商业数据与机器学习如今与国家一道，共同生产海洋秩序。"),
        P("为什么不可或缺。", "全球贸易高度集中于狭窄的海上咽喉：马六甲海峡日均通行超过二百艘次，还有台湾海峡、霍尔木兹海峡与苏伊士运河。海洋过于辽阔、拥挤、管辖权过于碎片化，人工分析与传统巡逻无法覆盖。人工智能因此成为必需，理由有五：提升高密度航道的航行安全与避碰；融合卫星、雷达、光学影像与射频信号，提升监视与异常识别能力，识别关闭或伪造自动识别系统（AIS）的“暗船”；改进资源分配，把舰机与人力导向高风险目标而非良性信号；通过标准化港口、海关与渔业数据，简化机构间与国际协调；支撑无人海上系统的安全运行，巡护关键海底电缆与管道。"),
        P("规模感。", "要理解传统追踪的缺口，可参考保罗等学者 2024 年的研究：全球约 75% 的工业渔船与约 25% 的运输与能源船舶未被追踪，在亚洲水域这一比例升至 31%。没有人工智能驱动的卫星融合，海上执法实际上是在“黑暗中”管理约四分之一的全球航运与四分之三的工业捕捞。"),
        P("从“看船”到“驾船”。", "人工智能不只是从太空看船，也越来越在海上驾船。自主性从商船延伸至完全自主决策的船舶。2026 年 5 月，国际海事组织通过《海上自主水面船舶规则》，为 2032 年前形成强制性全球规则铺路。三大治理支柱值得注意：其一，人类船长——无论身在船上还是岸基远程操作中心——保留最终指挥与干预权；其二，法律与避碰规则，确保自主避碰符合国际海上避碰规则；其三，网络与安全治理，要求具备可信的“召回”能力，以应对导航系统欺骗、劫持与争议水域中的两用升级。"),
        P("合作如何借力。", "没有任何一支海军或海警能在全球海洋上享有单方面权威或持续传感覆盖，多边合作因此把人工智能当作力量倍增器，方式有五：融合商业卫星、雷达与射频数据，生成非密共同作战图像，使航天大国能向沿海小国共享可行动的威胁预警而不暴露机密来源；连接不断扩展的区域信息融合中心网络，如新加坡与印度的信息融合中心，上月巴西也新设了一个；推动可互操作的软件；把自主无人监视平台与海警执法网络对接；利用多边论坛协调技术标准、培训与证据规则。"),
        P("四个平台与两个共性。", "他展示了四个在不同区域把合作落到实处的平台。这些平台有两个共同点：一是为操作人员提供人工智能辅助的多语种翻译；二是运用机器学习预测太平洋区域的气候趋势。但坦率地说，这四个平台的包容性低于预期。"),
        P("四重壁垒。", "尽管技术进步显著，人工智能在国际海上合作中的采用仍面临四重深层结构性壁垒，其性质更多是政治与法律而非技术。第一，主权、信任与密级问题：海上安全机构仍不愿彼此共享原始数据。第二，法律、证据与问责缺口：外国供应商生成的卫星探测结果常难以满足国内刑事证据标准，自主系统事故的跨境责任在《联合国海洋法公约》下仍不明确。第三，技术互操作与商业依赖：遗留数据库互不兼容，对私人卫星公司的重度依赖带来供应商依赖风险。第四，能力不对称：发展中沿海国往往缺乏带宽与数据分析能力，而这些网络正积极实施导航信号欺骗并搜寻网络漏洞。"),
        P("区域经验。", "印度尼西亚与马来西亚至今未加入《亚洲地区反海盗及武装劫船合作协定》的正式条约成员，原因在于主权敏感、国内管辖争议，以及对海上事件如何报告与培训的顾虑。而设在吉隆坡的国际海事局海盗报告中心之所以有效，恰恰因为它是非政府的行业信息交换机构，绕开了国家主权的瓶颈。对人工智能赋能海上治理而言，教训很清楚：算法无法把政治不信任自动化掉。持久的合作需要灵活、尊重主权的架构，把公私报告、透明的人工复核与面向小国的持续能力建设结合起来。"),
    ],
    "en_ps": [
        P("The question.", "Speaking for the second time at the symposium, he addresses a different topic: the intersection of artificial intelligence and global maritime security governance. He asks three questions: why AI has become an operational necessity at sea; how states and regional coalitions use it for international cooperation; and why political, legal and institutional barriers continue to slow adoption, particularly across the Indo-Pacific."),
        P("What maritime security governance is.", "Maritime security governance is not naval warfare or unilateral sea control; it is a multi-level system of international law grounded in UNCLOS and the International Maritime Organization, together with formal institutions, informal norms and multi-actor practice, maintaining good order at sea against interconnected threats — from geopolitical friction and sabotage of critical infrastructure to piracy, smuggling and illegal fishing. Governance is not a static set of rules: it operates through coordination rather than top-down control, inherently involves public and private actors, and represents continuous interaction rather than a single formal hierarchy. Placing AI at the nexus of global governance and maritime security highlights how private commercial data and machine learning now co-produce ocean order alongside states."),
        P("Why it is indispensable.", "Global trade is hyper-concentrated through narrow chokepoints: the Strait of Malacca averages well over 200 transits a day, alongside the Taiwan Strait, Hormuz and Suez. The oceans are too vast, congested and jurisdictionally fragmented for human analysts and traditional patrols. AI has become imperative for five reasons: it enhances navigational safety and collision avoidance in high-density lanes; it transforms surveillance and anomaly detection by fusing satellite, radar, optical imagery and radio-frequency emissions, exposing “dark” vessels that switch off or spoof their AIS transponders; algorithms improve resource allocation, directing ships, aircraft and naval assets to high-risk targets rather than benign signals; AI simplifies institutional and international coordination by standardising fragmented port, customs and fisheries data; and it enables the secure operation of unmanned maritime systems patrolling critical subsea cables and pipelines."),
        P("Scale.", "To appreciate the gap in traditional tracking, consider the 2024 study by Paulo and colleagues: roughly 75 per cent of the world's industrial fishing vessels and about 25 per cent of transport and energy vessels are untracked, rising to 31 per cent in Asian waters. Without AI-driven satellite fusion, maritime authorities are effectively governing a quarter of global shipping and three quarters of industrial fishing in the dark."),
        P("From watching ships to navigating them.", "AI is not only watching ships from space; it is increasingly navigating them at sea. Autonomy spans a spectrum from commercial vessels to fully unmanned ships making independent decisions. In May 2026 the International Maritime Organization adopted its Maritime Autonomous Surface Ships Code, setting a pathway to mandatory global rules by 2032. Three governance pillars stand out: a certified human master, on board or at a shore-based remote operations centre, retains ultimate command and intervention authority; legal and collision-prevention rules ensure autonomous avoidance respects the international rules of the road; and cyber and security governance mandates trusted call-back capabilities against navigation spoofing, hijacking and dual-use escalation in contested waters."),
        P("How cooperation leverages AI.", "No navy or coast guard enjoys unilateral authority or continuous sensor coverage across the oceans, so multilateral cooperation uses AI as a force multiplier in five ways: fusing commercial satellite, radar and radio-frequency data into unclassified common operating pictures, allowing spacefaring states to share actionable threat alerts with smaller coastal states without exposing classified sources; linking a growing network of regional information fusion centres, such as Singapore's IFC and India's IFC-IOR, with a new centre established in Brazil last month; powering interoperable software; pairing autonomous unmanned watchers with coast guard and network enforcement; and using multilateral forums to harmonise technical standards, training and evidentiary rules."),
        P("Four platforms, two common features.", "He presents four platforms operationalising this cooperation across regions. Two features unite them: AI-assisted multilingual translation for operators, and machine learning to predict climate trends across the Pacific. Yet these platforms are less inclusive than one might expect."),
        P("Four barriers.", "Despite technological strides, AI adoption in international maritime cooperation faces four deep structural barriers that are ultimately more political and legal than technical. First, sovereignty, trust and classification: maritime security agencies remain reluctant to share raw data. Second, legal, evidentiary and accountability gaps: satellite detections generated by a foreign vendor often struggle to meet domestic criminal evidentiary standards, while cross-border liability for autonomous accidents remains ambiguous under UNCLOS. Third, technical interoperability and commercial dependency: incompatible legacy databases create friction, and heavy reliance on private satellite firms raises vendor-dependency risk. Fourth, capacity asymmetries persist: developing coastal states often lack bandwidth and data-analysis capability, even as these networks actively spoof navigational signals and probe for cyber vulnerabilities."),
        P("Regional lessons.", "Indonesia and Malaysia remain outside formal treaty membership of ReCAAP, the regional cooperation on combating piracy and armed robbery at sea, because of sovereignty sensitivities, domestic jurisdictional debates and concerns over how incidents are reported and investigated. Meanwhile the International Maritime Bureau's Piracy Reporting Centre in Kuala Lumpur works precisely because it is a non-governmental industry clearing house that bypasses state sovereignty bottlenecks. The lesson for AI-enabled maritime governance is clear: algorithms cannot automate away political distrust. Lasting cooperation requires flexible, sovereignty-respecting architectures combining public and private reporting, transparent human review and sustained capacity building for smaller states."),
    ],
})

# 6 伊姆兰·阿里
SP.append({
    "cn": "（六）伊姆兰·阿里", "en": "Imran Ali",
    "topic_en": "From Cybersecurity to AI Security: The Emerging Global AI Governance Architecture—Perspectives from the Global South",
    "meta": [
        {"kc": "职务", "ke": "Position", "vc": "巴基斯坦信德大学国际关系系副教授",
         "ve": "Associate Professor, Department of International Relations, University of Sindh, Pakistan"},
        {"kc": "题目", "ke": "Topic", "vc": "从网络安全到人工智能安全：新兴的全球人工智能治理架构——来自全球南方的视角",
         "ve": "From Cybersecurity to AI Security: The Emerging Global AI Governance Architecture—Perspectives from the Global South"},
    ],
    "cn_ps": [
        P("为什么这个题目重要。", "人工智能过去只是计算机科学内部的话题，在 AI 这一学科内部讨论；今天，计算机科学家、经济学家、战略研究者、学者与政策制定者都在讨论它，霸权国也在讨论它。议题的参与结构本身发生了变化，这正是本题的意义所在。"),
        P("规范先于法律。", "他要提出的第一个观察是“规范先于法律”。在网络安全阶段，先出现的是一套规范，然后才是法律；各国都希望本国的管辖权先于国际规则，但实践中困难重重。因为每个行为体都有自己的意愿、自己的支配地位、自己的权力——无论是信息技术权力还是霸权性的政治权力——最终是权力书写了规则。美国、中国等行为体写下规则，事情便如此发生了。"),
        P("缺失的合法性。", "由此产生一个令人不适的教训：治理可以借用语言、制度，可以借用各种安排，但始终没有解决法律的合法性问题，也没有把各方真正聚合到同一个安全立场上。"),
        P("三个层次。", "他提出一个分析谱系，分三层展开：第一层是人工智能能做什么；第二层是机构用人工智能做什么；第三层最为重要，即各方持什么立场，这一层没有人可以缺席。"),
        P("例证一：选举。", "第一个例证是选举。从斯洛伐克到印度、孟加拉国、巴基斯坦，选举中的信息整合正在生成一种国家安全学说。保护选票变成“安全化”的法案，言论成为法案的对象，并进而成为平台与内容监管。全球南方的选举，正在成为人工智能虚假信息的实验场；而这些国家缺乏应对冲突的资源。"),
        P("例证二：金融欺诈。", "第二个例证是金融欺诈。他提到香港的一起案件：深度伪造的视频会议中，财务总监的形象出现并下达指令，2500 万美元被转走。这件事的重要性在于：最容易暴露于移动支付与智能代理风险的系统，多半在南方，而不是在西方或发达世界。"),
        P("例证三：安全化的成就。", "第三个例证是安全化的成就：人工智能安全已成为国家间议题，也成为非传统问题——不再是“我的问题”，而是“我们的问题”。这种安全上的相互依赖值得注意：气候变化、环境退化、恐怖主义等议题已经讨论二十多年仍未找到结论，而人工智能几乎在两年多的时间里就完成了这一转变。"),
        P("理论工具。", "他借用哥本哈根学派的安全化理论：谁宣布威胁（安全化行为体）、什么被视为受威胁的对象（指涉对象）、谁将承受后果（受众）、以及通过何种言语行为完成。安全化与去安全化的层次，决定了什么被视为常态。关键问题是谁有权决定何种言论可以适用、何种政策与之相关——这恰恰区分了“安全化”与“过度安全化”。"),
        P("五类议题与治理架构。", "人工智能正被安全化，并可归入五类主要议题，且每天都在变化：新的法案、新的议会会期、新的组织、新的对话不断出现，且以一种颇为激进的方式推进。原因在于外部环境：各国需要安全，于是把人工智能安全化，把人工智能作为共同安全、作为人的安全来处理。此后机构开始行动。但问题仍在：谁在场，谁缺席。他的判断是，全球南方在这一进程中是缺席的。"),
        P("架构的三个层次。", "从架构看，存在硬法——有强政府体制支撑，如中国；存在软法——把监管纳入其中；还有企业与行业自治机构，各国政府也借其覆盖经济与其他领域，业界正在尽力而为。亚洲地区的第一层，核心是以人为本、风险导向与民主，这些都属于人权话语；中国强调国家安全，联合国则做了大量工作。他尝试把这些要素与“谁在做什么、全球南方实际发生了什么”的制度图景结合起来。"),
        P("结论。", "如果不承认南方国家不同的对象与关切，不在能够产生变化的层面上扩展参与，不提供能力建设，那么南方国家只能依赖外部资金与方案，问题与依赖会不断累积，事情会越来越复杂。"),
    ],
    "en_ps": [
        P("Why the topic matters.", "AI used to be discussed inside computer science, within the discipline itself. Today computer scientists, economists, strategists, academics and policymakers discuss it — and so do hegemonic powers. The participation structure of the debate has itself changed, and that is the point of the topic."),
        P("Norm before law.", "His first observation is that norms precede law. In the cybersecurity phase a set of norms came first and law followed; every state wanted national jurisdiction to precede international rules, but practice proved difficult. Every actor has its own preferences, its own dominance, its own power — whether the power of information technology or hegemonic political power — and in the end power writes the rules. The United States and China wrote them, and matters proceeded accordingly."),
        P("The missing legitimacy.", "An uncomfortable lesson follows: governance may borrow languages, institutions and arrangements, but it has not settled the legitimacy of law, nor brought the parties together into a single security position."),
        P("Three layers.", "He offers a three-layer spectrum: what AI can do; what institutions do with it; and, most importantly, what stance each actor takes, a layer in which nobody can be absent."),
        P("First example: elections.", "From Slovakia to India, Bangladesh and Pakistan, the integration of information in elections is generating a national security doctrine. Protecting the vote becomes a securitising act; speech becomes the object of legislation, and then of platform and content regulation. Elections in the Global South are becoming a testing ground for AI misinformation, while these states lack the resources to counter conflict."),
        P("Second example: financial fraud.", "He cites a case in Hong Kong: in a deepfaked video conference the figure of a chief financial officer appeared and gave instructions, and USD 25 million was transferred. Its significance is that the systems most exposed to mobile money and agentic risk are mostly in the South, not in the West or the developed world."),
        P("Third example: the achievement of securitisation.", "AI security has become an interstate concern and a non-traditional problem — no longer “my problem” but “our problem”. The interdependence is striking: climate change, environmental degradation and terrorism have been debated for more than two decades without conclusion, whereas AI completed that transition in little more than two years."),
        P("Theoretical tools.", "He draws on the Copenhagen School: who declares the threat, the securitising actor; what is said to be existentially threatened, the referent object; who will suffer, the audience; and through what speech act. The layers of securitisation and desecuritisation determine what counts as normal. The key question is who decides which speech applies and which policy is relevant — precisely what distinguishes securitisation from over-securitisation."),
        P("Five categories and the architecture.", "AI is being securitised and can be grouped into five main categories, changing daily: new acts, new parliamentary sessions, new organisations, new dialogues, advancing in a rather aggressive manner. The driver is external: states need security, so they securitise AI security, treating AI as common security and as human security. Institutions then begin to act. But the problem remains: who is present and who is missing. His claim is that the Global South is missing."),
        P("Three layers of architecture.", "There is hard law, backed by strong governmental systems, as in China; soft law, which incorporates regulation; and corporate and industry self-governance, which governments also use to cover the economy and other domains, with industry doing its best. The first layer in Asia centres on being human-centric, risk-oriented and democratic — all of which fall under human rights discourse; China emphasises national security, and the United Nations has done a great deal. He seeks to combine these elements with a map of who is doing what and what is actually happening in the Global South."),
        P("Conclusion.", "Unless the different objects and concerns of Southern states are recognised, unless participation is expanded at the level where change is made, and unless capacity is provided, Southern states will depend on external funding and templates, and the problems and the dependency will compound."),
    ],
})

CH.append({"cn": "二、专题发言", "en": "Presentations", "info": [], "speakers": SP})

# ---------------------------------------------------------------- 三、闭幕式
CL = []
CL.append({
    "cn": "（一）马帆：闭幕主持", "en": "Ma Fan: Chairing the Closing",
    "topic_en": "Closing Ceremony",
    "meta": [
        {"kc": "职务", "ke": "Position", "vc": "西南政法大学白昃战略研究院院长",
         "ve": "President, Baize Institute for Strategic Studies, Southwest University of Political Science and Law"},
        {"kc": "环节", "ke": "Role", "vc": "闭幕式主持", "ve": "Chair of the closing ceremony"},
    ],
    "cn_ps": [
        P("开场。", "各位专家、各位老师还意犹未尽，但此刻每个人共同的感受大概是饥肠辘辘。为了大家的健康，当前最大的“安全治理”，就是吃饭。"),
        P("议程。", "直入主题，有请白昃战略研究院首席专家涂华忠研究员作会议总结。"),
    ],
    "en_ps": [
        P("Opening.", "The experts and colleagues would happily continue, but the feeling shared by everyone at this moment is hunger. For the sake of everyone's health, the most pressing task of security governance right now is dinner."),
        P("Agenda.", "Coming straight to the point, he invites Mr Tu Huazhong, Chief Expert and Research Fellow of the Baize Institute, to deliver the conference summary."),
    ],
})

CL.append({
    "cn": "（二）涂华忠：会议总结", "en": "Tu Huazhong: Conference Summary",
    "topic_en": "Concluding Remarks",
    "meta": [
        {"kc": "职务", "ke": "Position", "vc": "西南政法大学白昃战略研究院首席专家、研究员",
         "ve": "Chief Expert and Research Fellow, Baize Institute for Strategic Studies, Southwest University of Political Science and Law"},
        {"kc": "环节", "ke": "Role", "vc": "会议总结", "ve": "Conference summary"},
    ],
    "cn_ps": [
        P("致谢与问候。", "他感谢马帆院长给予主持闭幕并作总结的机会。刚才他用乌尔都语、泰语以及其他语言向在座各位专家问候——过去十多年、二十年里，他一直希望学习更多语言，以此建立自己的专业壁垒，并在专业基础上不断提升，这是一个长期的过程。"),
        P("一个被击碎的设想。", "然而过去两三年，尤其是人工智能的快速发展，击碎了这个设想。他现在每天担心的是：失去工作怎么办，被人工智能替代怎么办。这样的情形正在发生——人工智能目前触及约八成的工作岗位，未来五年可能替代两成到三成的岗位。"),
        P("焦虑的来源。", "今天听到的许多词汇，来自加拿大、巴基斯坦等地的朋友所讲的，是挑战、竞争、安全。这些词汇背后反映的都是一种焦虑。焦虑从何而来？如果人工智能掌握在错误的人手中，而不是正确的人手中，那么结果可能是人类真的会被人工智能替代，甚至被消灭。这正是我们所担心的，也正是今天要开这样一次会议的原因。"),
        P("为什么需要坐下来谈。", "在人工智能带来的大变局背景下，需要坐在一起讨论、商量，解决人工智能发展过程中面临的政治分歧与法律挑战。可以看到，现实中的法律与规则很难应对这样的挑战，尤其是当它长期处于滞后状态时。这也是系统化举办这样一次会议的重要意义。"),
        P("第五次会议与学科优势。", "这是第五次举办全球安全治理学术会议。西南政法大学有两个很有名的学科，一个是政治学，一个是法学。他希望如去年所提到的，各位能输送更多国际学生来校学习，也希望学校能够搭建这样一个平台，邀请更多国际学生来学习政治学与法学的专业知识，并希望本次会议能开启一个新的对话平台。"),
        P("期许。", "希望明年还能在这里与各位相聚。祝愿大家在重庆停留愉快，归途平安。"),
    ],
    "en_ps": [
        P("Thanks and greetings.", "He thanks President Ma Fan for the opportunity to chair the closing and deliver the summary. He had just greeted the experts present in Urdu, Thai and other languages — for ten or twenty years he has sought to learn more languages, to build a professional barrier of his own and to keep improving on his disciplinary foundation, a long-term process."),
        P("An ambition unsettled.", "Yet over the past two or three years, and especially with the rapid development of AI, that ambition has been unsettled. What worries him daily now is what happens if he loses his job, if AI replaces him. And this is happening: AI already touches some 80 per cent of jobs and may displace 20 to 30 per cent within five years."),
        P("The source of anxiety.", "Much of what we heard today — from friends from Canada and Pakistan — turned on challenge, competition and security. Behind those words lies anxiety. Where does it come from? If AI falls into the wrong hands rather than the right ones, the result may be that humanity is genuinely replaced by AI, or even eliminated. That is what we fear, and that is why this conference is necessary."),
        P("Why we must sit down together.", "Against the great transformation AI brings, we need to sit together, discuss and deliberate, and resolve the political disagreements and legal challenges that arise in the course of AI development. Law and rules in the real world struggle to meet such challenges, especially when they remain chronically behind. This is the significance of holding the conference systematically."),
        P("The fifth meeting and the disciplines.", "This is the fifth symposium on global security governance. Southwest University of Political Science and Law has two renowned disciplines, political science and law. He hopes, as he said last year, that colleagues will send more international students to study at the university, that the university can build a platform to invite more international students to study political science and law, and that this conference will open a new platform for dialogue."),
        P("Looking ahead.", "He hopes we can meet here again next year, wishes everyone a pleasant stay in Chongqing and a safe journey home."),
    ],
})

CL.append({
    "cn": "（三）马帆：闭幕致辞", "en": "Ma Fan: Closing Remarks",
    "topic_en": "Declaration of Close",
    "meta": [],
    "cn_ps": [
        P("三句话。", "代表会议主办方，他讲三句话。第一句，感谢各位专家学者、老师与同学的支持。第二句，期待明年还能在这个地方与各位专家学者、老师再次相聚。第三句，预祝大家圣诞节快乐、元旦快乐。"),
        P("宣布闭幕。", "他宣布本次会议圆满结束，并提醒各位：接下来最重要的任务就是吃饭。"),
    ],
    "en_ps": [
        P("Three sentences.", "On behalf of the organisers he offers three sentences. First, thanks to all the experts, scholars, teachers and students for their support. Second, the hope that we may meet again in this place next year. Third, best wishes for a merry Christmas and a happy New Year."),
        P("The close.", "He declares the symposium successfully concluded, and reminds everyone that the most important task now is dinner."),
    ],
})

CH.append({
    "cn": "三、闭幕式", "en": "Closing Ceremony",
    "info": [
        {"kc": "主持", "ke": "Chair", "vc": "马帆　Ma Fan", "ve": "西南政法大学白昃战略研究院院长"},
        {"kc": "时间", "ke": "Time", "vc": "2026年12月18日 17:45—18:05", "ve": "17:45–18:05, 18 December 2026"},
        {"kc": "地点", "ke": "Venue", "vc": "重庆嘉泊汀酒店 三楼嘉禧厅", "ve": "Jiaxi Hall (3rd Floor), Jabertin Hotel, Chongqing"},
    ],
    "speakers": CL,
})

DOC = {
    "cn": "第四主题　AI治理与全球南方",
    "en": "Forum 4 · AI Governance and the Global South",
    "full_cn": "第四主题　AI治理与全球南方——发展中国家的参与、诉求与话语权",
    "full_en": "Forum 4 · AI Governance and the Global South: The Participation, Aspirations, and Discursive Power of Developing Countries",
    "time": "2026年12月18日 16:35—18:05",
    "chapters": CH,
}
