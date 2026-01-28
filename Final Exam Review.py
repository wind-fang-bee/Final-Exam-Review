import streamlit as st

# --- 页面配置 ---
st.set_page_config(page_title="化工热力学：全书终极挑战", layout="wide")

# --- 题目数据结构 ---
# 格式: (Question, [Options], CorrectIndex, Explanation)
# 为了代码简洁，Level 1 采用精简模式，覆盖全书 Ch1-Ch6

# ===========================
# 题库生成 (Question Bank)
# ===========================

# --- Level 1: 基础概念 (60题, 每题1分) ---
l1_questions = [
    # Ch1: 绪论与第一定律
    ("孤立体系的熵变总是大于或等于零。", ["对", "错"], 0, "熵增原理：孤立体系熵永不减少。"),
    ("状态函数的数值仅取决于体系的始态和终态，与路径无关。", ["对", "错"], 0, "这是状态函数的定义（如 U, H, S）。"),
    ("功 (W) 和热 (Q) 都是状态函数。", ["对", "错"], 1, "错，功和热是路径函数。"),
    ("对于理想气体，内能 U 仅是温度 T 的函数。", ["对", "错"], 0, "焦耳实验结论。"),
    ("可逆过程的热效率是所有循环中最高的。", ["对", "错"], 0, "卡诺定理。"),
    ("敞开体系不仅有能量交换，还有物质交换。", ["对", "错"], 0, "定义。"),
    ("绝热过程就是等熵过程。", ["对", "错"], 1, "错，只有可逆绝热才是等熵。"),
    ("焓 H 的定义式是 H = U + PV。", ["对", "错"], 0, "定义。"),
    ("Cp 总是大于 Cv (对于气体)。", ["对", "错"], 0, "因为膨胀做功 R。"),
    ("热力学第一定律的本质是能量守恒定律。", ["对", "错"], 0, "正确。"),

    # Ch2: PVT 关系
    ("在临界点，流体的气液两相性质变得无法区分。", ["对", "错"], 0, "临界点特征。"),
    ("偏心因子 ω 反映了分子形状与球形的偏离程度。", ["对", "错"], 0, "定义。"),
    ("维里方程 (Virial EOS) 只有物理意义，没有经验参数。", ["对", "错"], 1, "错，虽然有统计力学基础，但系数常由实验定。"),
    ("压缩因子 Z = 1 表示流体表现为理想气体。", ["对", "错"], 0, "定义 Z = PV/RT。"),
    ("RK 方程是立方型状态方程。", ["对", "错"], 0, "Redlich-Kwong 是最早的立方型之一。"),
    ("对应态原理认为：在相同的对比温度 Tr 和对比压力 Pr 下，不同气体的 Z 相近。", ["对", "错"], 0, "对应态原理核心。"),
    ("第二维里系数 B 仅是压力的函数。", ["对", "错"], 1, "错，B 仅是温度的函数。"),
    ("范德华方程中的 a 代表分子间引力，b 代表分子体积。", ["对", "错"], 0, "物理意义。"),
    ("液体很难被压缩，所以其等温压缩系数很小。", ["对", "错"], 0, "常识。"),
    ("真实气体的 Z 总是小于 1。", ["对", "错"], 1, "错，高压下 Z > 1 (斥力主导)。"),

    # Ch3: 纯流体性质
    ("吉布斯自由能 G = H - TS。", ["对", "错"], 0, "定义。"),
    ("麦克斯韦关系式 (Maxwell) 将难以测量的熵变与 P-V-T 数据联系起来。", ["对", "错"], 0, "Maxwell 的主要用途。"),
    ("剩余性质 (Residual Property) 定义为真实气体性质与同 T,P 下理想气体性质之差。", ["对", "错"], 0, "定义。"),
    ("对于纯物质，气液平衡时，汽相和液相的化学势相等。", ["对", "错"], 0, "相平衡判据。"),
    ("逸度 (Fugacity) 的单位是能量 (J/mol)。", ["对", "错"], 1, "错，逸度单位是压力 (Pa)。"),
    ("逸度系数 φ = f / P。", ["对", "错"], 0, "定义。"),
    ("理想气体的逸度系数等于 1。", ["对", "错"], 0, "f = P, φ = 1。"),
    ("Clapeyron 方程可用于计算饱和蒸汽压随温度的变化。", ["对", "错"], 0, "dP/dT = ΔH / (TΔV)。"),
    ("节流膨胀 (Joule-Thomson) 过程是等焓过程。", ["对", "错"], 0, "定义。"),
    ("Helmholtz 自由能 A = U - TS。", ["对", "错"], 0, "定义。"),

    # Ch4: 溶液热力学
    ("偏摩尔性质是强度性质。", ["对", "错"], 0, "虽然与数量有关，但本身是强度量。"),
    ("吉布斯-杜亥姆 (Gibbs-Duhem) 方程描述了混合物中各组分偏摩尔性质变化的相互约束。", ["对", "错"], 0, "∑ x_i dM_i = 0。"),
    ("理想溶液混合过程中，混合体积变化 ΔV_mix = 0。", ["对", "错"], 0, "理想溶液特征。"),
    ("理想溶液混合过程中，混合熵变 ΔS_mix = 0。", ["对", "错"], 1, "错，熵总是增加的。"),
    ("路易斯-兰德尔 (Lewis-Randall) 规则适用于理想溶液及其组分。", ["对", "错"], 0, "f_i_hat = x_i f_i_pure。"),
    ("活度系数 γ 表示真实溶液偏离理想溶液的程度。", ["对", "错"], 0, "定义。"),
    ("无限稀释活度系数是指 x_i 趋近于 1 时的 γ 值。", ["对", "错"], 1, "错，是 x_i 趋近于 0。"),
    ("对于理想溶液，活度系数 γ = 1。", ["对", "错"], 0, "定义。"),
    ("超额性质 (Excess Property) 是真实溶液性质与理想溶液性质之差。", ["对", "错"], 0, "定义。"),
    ("亨利定律 (Henry's Law) 通常适用于高浓度溶质。", ["对", "错"], 1, "错，适用于稀溶液溶质。"),

    # Ch5: 相平衡
    ("相律公式 F = C - P + 2 中，2 代表 T 和 P。", ["对", "错"], 0, "正确。"),
    ("对于二元气液平衡，自由度 F = 2。", ["对", "错"], 0, "C=2, P=2, F=2-2+2=2。"),
    ("泡点 (Bubble Point) 是指液体开始沸腾的温度/压力。", ["对", "错"], 0, "定义。"),
    ("露点 (Dew Point) 是指气体开始冷凝的温度/压力。", ["对", "错"], 0, "定义。"),
    ("共沸物的气相组成 y 和液相组成 x 相等。", ["对", "错"], 0, "定义。"),
    ("Rachford-Rice 方程用于计算闪蒸过程的气化分率。", ["对", "错"], 0, "正确。"),
    ("正偏差体系 (γ > 1) 容易形成最低共沸物。", ["对", "错"], 0, "P 高，T 低。"),
    ("Wilson 方程可以描述液液分层现象。", ["对", "错"], 1, "错，Wilson 无法预测分层。"),
    ("NRTL 和 UNIQUAC 模型都基于局部组成概念。", ["对", "错"], 0, "正确。"),
    ("Poynting 因子通常在高压下才需要考虑。", ["对", "错"], 0, "低压下接近 1。"),

    # Ch6: 化学反应平衡
    ("化学反应平衡常数 K 仅是温度的函数。", ["对", "错"], 0, "对于标准态，K=f(T)。"),
    ("对于吸热反应，升高温度，平衡常数 K 增大。", ["对", "错"], 0, "van't Hoff 规则。"),
    ("增加压力有利于分子数增加的反应。", ["对", "错"], 1, "错，有利于分子数减少的反应。"),
    ("反应平衡时，吉布斯自由能变化 ΔG = 0。", ["对", "错"], 0, "判据。"),
    ("标准态吉布斯自由能变化 ΔG° 与温度无关。", ["对", "错"], 1, "错，是 T 的函数。"),
    ("反应坐标 ε 的最大值是 1。", ["对", "错"], 1, "错，取决于化学计量数和进料。"),
    ("惰性气体的加入不会改变平衡常数 K，但可能改变平衡组成。", ["对", "错"], 0, "正确。"),
    ("化学平衡的条件是 Σ ν_i μ_i = 0。", ["对", "错"], 0, "基本判据。"),
    ("对于气相反应，Ky (组成平衡常数) 总是等于 K。", ["对", "错"], 1, "错，Ky 还与 P 有关。"),
    ("逸度系数法可以用于真实气体的反应平衡计算。", ["对", "错"], 0, "正确。")
]

# --- Level 2: 公式与计算基础 (20题, 每题1分) ---
l2_questions = [
    ("dH = TdS + VdP 适用的条件是：", ["可逆过程", "封闭体系，可逆过程，只做体积功", "任何过程", "理想气体"], 1, "热力学基本方程限制条件。"),
    ("理想气体的内能变化 dU 等于：", ["CvdT", "CpdT", "TdS", "VdP"], 0, "理想气体 dU = Cv dT。"),
    ("压缩因子 Z 的定义式：", ["RT/PV", "PV/RT", "P/RT", "PV"], 1, "无量纲化。"),
    ("纯组分逸度系数 ln(φ) 计算公式 (利用 Z)：", ["∫(Z-1)/P dP", "∫(Z)/P dP", "∫(Z-1)/T dT", "Z-1"], 0, "剩余性质积分公式。"),
    ("Gibbs-Duhem 方程的形式 (恒温恒压)：", ["Σ xi dμi = 0", "Σ μi dxi = 0", "Σ xi dHi = 0", "Σ xi dVi = 0"], 0, "化学势的约束。"),
    ("路易斯-兰德尔规则表达式：", ["f_i = y_i P", "f_i = x_i f_i^0", "f_i = x_i P_sat", "f_i = γ_i x_i f_i^0"], 1, "理想溶液模型。"),
    ("修正的 Raoult 定律表达式：", ["yi P = xi Pi_sat", "yi P = xi γi Pi_sat", "yi P = xi Hi", "yi = K xi"], 1, "引入活度系数。"),
    ("亨利定律表达式：", ["Pi = xi Hi", "Pi = xi Pi_sat", "fi = xi fi^0", "fi = yi P"], 0, "稀溶液溶质。"),
    ("二元气液平衡泡点计算的判据：", ["Σ yi = 1", "Σ xi = 1", "Σ Ki = 1", "Σ αi = 1"], 0, "已知 x 求 y，y 加和为 1。"),
    ("露点计算的判据：", ["Σ yi = 1", "Σ xi = 1", "Σ Ki = 1", "Σ yi/Ki = 1"], 1, "已知 y 求 x，x 加和为 1。"),
    ("相对挥发度 α_12 定义：", ["K1/K2", "K2/K1", "P1_sat/P2_sat", "γ1/γ2"], 0, "分离难易度指标。"),
    ("Van't Hoff 方程 (d lnK / dT) 等于：", ["ΔH/RT^2", "-ΔH/RT^2", "ΔG/RT", "ΔS/R"], 0, "温度对平衡常数的影响。"),
    ("反应平衡常数 K 与 ΔG° 的关系：", ["K = exp(-ΔG°/RT)", "K = -RT ln(ΔG°)", "K = exp(ΔG°/RT)", "K = ΔH° - TΔS°"], 0, "核心联系。"),
    ("相律 F = C - P + 2，对于水的三相点 (C=1, P=3)，F 等于：", ["0", "1", "2", "3"], 0, "三相点固定。"),
    ("第二维里系数 B 是什么的函数？", ["T", "P", "V", "x"], 0, "B(T)。"),
    ("Margules 方程描述的是：", ["EOS", "活度系数与组成关系", "反应速率", "热容"], 1, "超额吉布斯能模型。"),
    ("Antoine 方程的形式 log(P_sat) = ：", ["A - B/(T+C)", "A + B/T", "AT + B", "A*exp(B/T)"], 0, "饱和蒸汽压经验公式。"),
    ("偏心因子 ω 的定义基于 Tr=0.7 时的：", ["Z", "log(Pr_sat)", "Vr", "Hr"], 1, "ω = -1.0 - log10(Pr_sat) at Tr=0.7。"),
    ("超额吉布斯能 G_E 与活度系数的关系：", ["G_E/RT = Σ xi ln γi", "G_E = RT ln γ", "G_E = Σ γi", "G_E/RT = Σ xi γi"], 0, "定义。"),
    ("绝热可逆膨胀过程，温度 T 会：", ["升高", "降低", "不变", "先升后降"], 1, "内能转化为功。")
]

# --- Level 3: 综合与逻辑 (10题, 每题2分) ---
l3_questions = [
    (
        "若计算得到的反应平衡常数 K=1e-5，说明：",
        ["反应进行得很完全", "反应几乎不进行", "反应速度很快", "反应速度很慢"],
        1,
        "K 很小说明平衡偏向反应物。动力学(速度)与热力学(K)无关。"
    ),
    (
        "对于二元体系，若存在恒沸点 (Azeotrope)，则在此点：",
        ["K1 = K2 = 1", "K1 = 1, K2 = 0", "α12 = 0", "γ1 = γ2 = 1"],
        0,
        "共沸点 y=x，所以 K=y/x=1。"
    ),
    (
        "在闪蒸计算中，若 Rachford-Rice 方程解出的 V/F < 0，说明：",
        ["进料是过冷液体", "进料是过热蒸汽", "进料处于两相区", "计算错误"],
        0,
        "气化分率为负，说明压力高于泡点压力，全是液体。"
    ),
    (
        "若某二元体系的活度系数 γ 随浓度变化很大且 γ > 1，最可能出现：",
        ["最低共沸点 (压力最高)", "最高共沸点 (压力最低)", "液液分层", "理想行为"],
        0,
        "正偏差大 -> 压力高 -> 沸点低 (Minimum Boiling)。"
    ),
    (
        "热力学一致性检验 (Thermodynamic Consistency Test) 主要是利用什么原理来检验汽液平衡数据？",
        ["能量守恒", "质量守恒", "Gibbs-Duhem 方程", "相律"],
        2,
        "检验 γ1 和 γ2 是否满足微分约束。"
    ),
    (
        "对于放热反应 (ΔH < 0)，为了提高平衡转化率，应该采取的操作是：",
        ["高温低压", "低温", "加催化剂", "移走反应物"],
        1,
        "放热反应，降温有利于平衡向右移动 (K增大)。"
    ),
    (
        "在立方型状态方程 (如 PR) 中，当 T < Tc 时，计算出的等温线可能出现 P 对 V 的导数大于 0 的区域，这代表：",
        ["亚稳态", "不稳定区 (物理上不存在)", "液相区", "气相区"],
        1,
        "机械稳定性要求 dP/dV < 0，违反此条件的区域是不稳定的。"
    ),
    (
        "要计算高压下气相反应的平衡组成，必须考虑：",
        ["逸度系数 φ_i", "活度系数 γ_i", "亨利系数", "Poynting 因子"],
        0,
        "高压气体非理想性用逸度系数修正。"
    ),
    (
        "对于水(1)-乙醇(2)体系，常压下存在共沸。若要分离它们，可以采用变压精馏，这是利用了：",
        ["共沸组成随压力变化而移动", "共沸点随压力消失", "乙醇挥发度变小", "水变重了"],
        0,
        "改变压力可以改变共沸组成，从而跨越共沸点。"
    ),
    (
        "对应态原理的三参数法引入偏心因子 ω，主要是为了改进对哪类物质的计算精度？",
        ["球形分子 (Ar, Kr)", "极性分子 (水, 醇)", "非球形/长链分子 (烃类)", "离子液体"],
        2,
        "Pitzer 三参数法主要针对非球形非极性分子。"
    )
]

# --- 状态初始化 ---
if 'score_l1' not in st.session_state:
    st.session_state.score_l1 = 0
if 'score_l2' not in st.session_state:
    st.session_state.score_l2 = 0
if 'score_l3' not in st.session_state:
    st.session_state.score_l3 = 0
if 'l1_submitted' not in st.session_state:
    st.session_state.l1_submitted = False
if 'l2_submitted' not in st.session_state:
    st.session_state.l2_submitted = False
if 'l3_submitted' not in st.session_state:
    st.session_state.l3_submitted = False

# --- 辅助函数：批量渲染题目 ---
def render_level(questions, level_key, points_per_q, submitted_flag):
    score = 0
    # 使用 Form 来批量提交
    with st.form(key=f"form_{level_key}"):
        user_answers = {}
        # 遍历题目
        for idx, q_data in enumerate(questions):
            q_text, options, correct_idx, expl = q_data
            st.markdown(f"**{idx+1}. {q_text}**")
            # 如果已经提交，显示正确与否，否则显示选项
            key = f"q_{level_key}_{idx}"
            
            # 记录用户选择
            user_choice = st.radio(
                f"L{level_key}-Q{idx+1}", 
                options, 
                key=key, 
                index=None, 
                label_visibility="collapsed",
                disabled=submitted_flag # 提交后锁定
            )
            user_answers[idx] = user_choice
            
            # 判分逻辑显示 (仅在提交后)
            if submitted_flag:
                if user_choice == options[correct_idx]:
                    st.success(f"✅ 正确 (+{points_per_q}分)")
                    score += points_per_q
                else:
                    st.error(f"❌ 错误。正确答案：{options[correct_idx]}")
                    st.info(f"💡 解析：{expl}")
            st.markdown("---")
        
        # 提交按钮
        if not submitted_flag:
            submit_btn = st.form_submit_button(f"提交 Level {level_key}")
            if submit_btn:
                return True, score # 返回 提交状态=True, 分数
        else:
            st.form_submit_button("已提交", disabled=True)
            return True, score # 保持分数
            
    return False, 0

# ===========================
# 界面布局
# ===========================

st.title("🏆 全书复习：化工热力学百得挑战")
st.markdown("""
本挑战共 **100分**，涵盖全书核心考点。请依次完成三个关卡。
*   **Level 1**: 基础概念判断 (60题, 60分)
*   **Level 2**: 公式与定义 (20题, 20分)
*   **Level 3**: 深度分析 (10题, 20分)
""")

# --- 侧边栏：计分板 ---
st.sidebar.header("📊 实时计分板")
total_score = st.session_state.score_l1 + st.session_state.score_l2 + st.session_state.score_l3
st.sidebar.metric("总分", f"{total_score} / 100")
st.sidebar.markdown(f"""
- **L1**: {st.session_state.score_l1} / 60
- **L2**: {st.session_state.score_l2} / 20
- **L3**: {st.session_state.score_l3} / 20
""")
if total_score >= 90:
    st.sidebar.success("🌟 学霸水平！")
elif total_score >= 60:
    st.sidebar.info("👍 及格万岁！")

# --- Level 1 区域 ---
with st.expander("📝 Level 1: 基础概念大通关 (60题/60分)", expanded=not st.session_state.l1_submitted):
    st.caption("请判断下列说法的正误或选出正确选项。")
    submitted, s1 = render_level(l1_questions, "1", 1, st.session_state.l1_submitted)
    if submitted and not st.session_state.l1_submitted:
        st.session_state.l1_submitted = True
        st.session_state.score_l1 = s1
        st.rerun()

# --- Level 2 区域 ---
with st.expander("📐 Level 2: 公式与原理连连看 (20题/20分)", expanded=st.session_state.l1_submitted and not st.session_state.l2_submitted):
    if not st.session_state.l1_submitted:
        st.warning("🔒 请先完成 Level 1。")
    else:
        st.caption("请为下列描述选择正确的公式或定义。")
        submitted, s2 = render_level(l2_questions, "2", 1, st.session_state.l2_submitted)
        if submitted and not st.session_state.l2_submitted:
            st.session_state.l2_submitted = True
            st.session_state.score_l2 = s2
            st.rerun()

# --- Level 3 区域 ---
with st.expander("🧠 Level 3: 深度逻辑分析 (10题/20分)", expanded=st.session_state.l2_submitted):
    if not st.session_state.l2_submitted:
        st.warning("🔒 请先完成 Level 2。")
    else:
        st.caption("这些题目需要一点思考。")
        submitted, s3 = render_level(l3_questions, "3", 2, st.session_state.l3_submitted)
        if submitted and not st.session_state.l3_submitted:
            st.session_state.l3_submitted = True
            st.session_state.score_l3 = s3
            st.rerun()

# --- 最终结算 ---
if st.session_state.l1_submitted and st.session_state.l2