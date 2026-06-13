import streamlit as st
import pandas as pd
import sqlite3

# إعدادات الصفحة بالهوية الرسمية
st.set_page_config(
    page_title="البوابة الذكية لإدارة وتوزيع الأعمال",
    page_icon="⚖️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# تطبيق الهوية البصرية الفخمة (العنابي والذهبي والأبيض) عبر الـ CSS
st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Tajawal:wght@400;500;700&display=swap');
    
    * {
        font-family: 'Tajawal', sans-serif !important;
        direction: rtl !important;
        text-align: right;
    }
    
    /* الخلفية العامة فخمة ومريحة للعين */
    .stApp {
        background-color: #fcfbf9;
    }
    
    /* تصميم الهيدر العلوي الفخم لمحاكاة المواقع الرسمية */
    .sjc-header {
        background: linear-gradient(135deg, #601020 0%, #4a0b18 100%);
        padding: 30px;
        border-radius: 12px;
        margin-bottom: 30px;
        border-bottom: 4px solid #c5a059;
        box-shadow: 0 10px 20px rgba(0,0,0,0.08);
        display: flex;
        justify-content: space-between;
        align-items: center;
        color: white;
    }
    
    .sjc-title {
        color: #ffffff !important;
        margin: 0 !important;
        font-size: 28px !important;
        font-weight: 700 !important;
        text-shadow: 1px 1px 2px rgba(0,0,0,0.3);
    }
    
    .sjc-subtitle {
        color: #c5a059 !important;
        margin-top: 5px !important;
        font-size: 16px !important;
    }

    /* العناوين الداخلية باللون العنابي الملكي */
    h1, h2, h3 {
        color: #601020 !important;
        font-weight: 700 !important;
    }
    
    /* البطاقات المنسقة للمحتوى */
    .sjc-card {
        background: #ffffff;
        padding: 30px;
        border-radius: 12px;
        box-shadow: 0 4px 12px rgba(0, 0, 0, 0.03);
        margin-bottom: 25px;
        border-right: 6px solid #601020;
        border-top: 1px solid #f1ece4;
        border-left: 1px solid #f1ece4;
        border-bottom: 1px solid #f1ece4;
    }
    
    /* الأزرار الذهبية الفخمة */
    .stButton>button {
        background: linear-gradient(135deg, #c5a059 0%, #b38f46 100%) !important;
        color: #ffffff !important;
        border-radius: 6px !important;
        padding: 12px 30px !important;
        font-weight: bold !important;
        font-size: 16px !important;
        border: none !important;
        box-shadow: 0 4px 10px rgba(197, 160, 89, 0.2) !important;
        transition: all 0.3s ease !important;
        width: 100%;
    }
    .stButton>button:hover {
        transform: translateY(-2px) !important;
        box-shadow: 0 6px 15px rgba(197, 160, 89, 0.4) !important;
        background: linear-gradient(135deg, #601020 0%, #4a0b18 100%) !important;
    }
    
    /* التبويبات الفاخرة */
    .stTabs [data-baseweb="tab-list"] {
        gap: 12px;
        background-color: #f0e9df;
        padding: 8px;
        border-radius: 8px;
    }
    .stTabs [data-baseweb="tab"] {
        padding: 12px 24px !important;
        border-radius: 6px !important;
        font-weight: 600 !important;
        color: #4a0b18 !important;
        background-color: transparent !important;
    }
    .stTabs [aria-selected="true"] {
        background-color: #601020 !important;
        color: #ffffff !important;
        box-shadow: 0 4px 10px rgba(96, 16, 32, 0.2);
    }
    
    /* جداول البيانات النظيفة والمحترفة */
    .stDataFrame {
        border: 1px solid #eadecc !important;
        border-radius: 8px !important;
        overflow: hidden !important;
    }
    
    /* الصناديق النصية وحقول الإدخال */
    .stTextInput>div>div>input, .stTextArea>div>div>textarea, .stSelectbox>div>div {
        border-radius: 6px !important;
        border: 1px solid #dcd1c0 !important;
        background-color: #fffcf9 !important;
    }
    .stTextInput>div>div>input:focus {
        border-color: #c5a059 !important;
    }
    </style>
""", unsafe_allow_html=True)

# الاتصال بقاعدة البيانات
conn = sqlite3.connect("tasks_sys.db", check_same_thread=False)
cursor = conn.cursor()

cursor.execute('''
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT UNIQUE,
    password TEXT,
    role TEXT
)''')

cursor.execute('''
CREATE TABLE IF NOT EXISTS tasks (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    employee_id INTEGER,
    title TEXT,
    inputs TEXT,
    status TEXT,
    results TEXT,
    FOREIGN KEY(employee_id) REFERENCES users(id)
)''')

cursor.execute('''
CREATE TABLE IF NOT EXISTS productivity (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    employee_id INTEGER,
    period TEXT,
    rate REAL,
    notes TEXT,
    FOREIGN KEY(employee_id) REFERENCES users(id)
)''')
conn.commit()

# الحسابات الافتراضية
cursor.execute("SELECT COUNT(*) FROM users")
if cursor.fetchone()[0] == 0:
    cursor.execute("INSERT INTO users (username, password, role) VALUES ('admin', 'admin123', 'مسؤول')")
    cursor.execute("INSERT INTO users (username, password, role) VALUES ('ahmed', '123', 'موظف')")
    cursor.execute("INSERT INTO users (username, password, role) VALUES ('salim', '123', 'موظف')")
    conn.commit()

def login_user(username, password):
    cursor.execute("SELECT id, username, role FROM users WHERE username=? AND password=?", (username, password))
    return cursor.fetchone()

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False
    st.session_state.user_id = None
    st.session_state.username = ""
    st.session_state.role = ""

# واجهة تسجيل الدخول الرسمية
if not st.session_state.logged_in:
    col1, col2, col3 = st.columns([1, 1.3, 1])
    with col2:
        st.markdown("<br><br>", unsafe_allow_html=True)
        st.markdown("""
            <div style='text-align: center; background-color: #601020; padding: 25px; border-radius: 12px 12px 0 0; border-bottom: 4px solid #c5a059;'>
                <h2 style='color: white !important; margin: 0; font-size: 24px;'>بوابة توزيع الأعمال الرقمية</h2>
                <p style='color: #c5a059; margin: 5px 0 0 0; font-size: 14px;'>المجلس الأعلى للقضاء - سلطنة عُمان</p>
            </div>
        """, unsafe_allow_html=True)
        
        with st.form("login_form"):
            st.markdown("<div style='padding-top: 10px;'></div>", unsafe_allow_html=True)
            username = st.text_input("👤 اسم المستخدم")
            password = st.text_input("🔒 كلمة المرور", type="password")
            st.markdown("<br>", unsafe_allow_html=True)
            submit = st.form_submit_button("تسجيل الدخول الآمن")
            if submit:
                user = login_user(username, password)
                if user:
                    st.session_state.logged_in = True
                    st.session_state.user_id = user[0]
                    st.session_state.username = user[1]
                    st.session_state.role = user[2]
                    st.rerun()
                else:
                    st.error("بيانات الدخول غير صحيحة، يرجى المحاولة مرة أخرى.")
else:
    # القائمة الجانبية الفخمة
    st.sidebar.markdown(f"<div style='text-align:center; padding:10px; background:#601020; color:white; border-radius:8px;'><b>المستخدم الحالي</b><br>{st.session_state.username}</div>", unsafe_allow_html=True)
    st.sidebar.markdown(f"<p style='text-align:center; color:#64748b; font-size:13px;'>الصلاحية الحالية: {st.session_state.role}</p>", unsafe_allow_html=True)
    st.sidebar.markdown("---")
    if st.sidebar.button("🚪 تسجيل الخروج المأمن"):
        st.session_state.logged_in = False
        st.session_state.user_id = None
        st.session_state.username = ""
        st.session_state.role = ""
        st.rerun()

    # الهيدر العلوي الملكي الثابت في كافة صفحات النظام الداخلي
    st.markdown(f"""
        <div class='sjc-header'>
            <div>
                <h1 class='sjc-title'>⚖️ البوابة الرقمية الموحدة لإدارة الأعمال والإنتاجية</h1>
                <p class='sjc-subtitle'>المجلس الأعلى للقضاء - لوحة تحكم مستوى: {st.session_state.role}</p>
            </div>
            <div style='text-align: left; color: #c5a059; font-weight: bold;'>سلطنة عُمان</div>
        </div>
    """, unsafe_allow_html=True)

    # --- واجهة المسؤول الملكية ---
    if st.session_state.role == "مسؤول":
        tab1, tab2, tab3, tab4 = st.tabs(["🏛️ إسناد وتوزيع المهام القضائية والإدارية", "📊 سجل الأعمال ومتابعة النتائج", "📈 تقارير الإنتاجية الدورية", "👥 إدارة الموظفين الحالية"])
        
        with tab1:
            st.markdown("<div class='sjc-card'>", unsafe_allow_html=True)
            st.subheader("إسناد وتوزيع عمل جديد")
            employees = pd.read_sql_query("SELECT id, username FROM users WHERE role='موظف'", conn)
            if not employees.empty:
                emp_options = {row['username']: row['id'] for index, row in employees.iterrows()}
                selected_emp = st.selectbox("اختر الموظف المختص بالعمل:", list(emp_options.keys()), key="task_emp")
                task_title = st.text_input("موضوع العمل / بيان المهمة:")
                task_inputs = st.text_area("المعطيات، المستندات والبيانات المسندة:")
                if st.button("إرسال واعتماد المهمة للنظام"):
                    if task_title and task_inputs:
                        cursor.execute("INSERT INTO tasks (employee_id, title, inputs, status, results) VALUES (?, ?, ?, 'قيد الانتظار', '')", 
                                       (emp_options[selected_emp], task_title, task_inputs))
                        conn.commit()
                        st.success(f"✅ تم إرسال العمل وتكليف الموظف ({selected_emp}) بنجاح.")
                    else:
                        st.warning("الرجاء تعبئة كل المعطيات المطلوبة.")
            st.markdown("</div>", unsafe_allow_html=True)

        with tab2:
            st.subheader("لوحة تتبع نتائج الأعمال المفتوحة")
            query = """
            SELECT tasks.id as 'رقم المعاملة', users.username as 'الموظف المختص', tasks.title as 'موضوع العمل', 
            tasks.inputs as 'البيانات الموردة', tasks.status as 'الحالة', tasks.results as 'النتيجة المعتمدة'
            FROM tasks JOIN users ON tasks.employee_id = users.id
            """
            tasks_df = pd.read_sql_query(query, conn)
            if not tasks_df.empty:
                st.dataframe(tasks_df, use_container_width=True)
                st.markdown("<div class='sjc-card'>", unsafe_allow_html=True)
                st.markdown("#### 📝 مراجعة المعاملة وإدخال نتائج التقييم والاعتماد")
                task_to_edit = st.selectbox("حدد رقم المعاملة المراد تعديلها (ID):", tasks_df['رقم المعاملة'].tolist())
                current_task = tasks_df[tasks_df['رقم المعاملة'] == task_to_edit].iloc[0]
                
                col1, col2 = st.columns(2)
                with col1:
                    new_status = st.selectbox("تعديل الحالة السيادية:", ["قيد الانتظار", "قيد التنفيذ", "مكتمل", "معلق"], index=["قيد الانتظار", "قيد التنفيذ", "مكتمل", "معلق"].index(current_task['الحالة']))
                with col2:
                    new_results = st.text_area("النتائج النهائية والتوجيهات المعتمدة من الإدارة:", value=current_task['النتيجة المعتمدة'])
                
                if st.button("تثبيت النتيجة واعتماد المعاملة"):
                    cursor.execute("UPDATE tasks SET status=?, results=? WHERE id=?", (new_status, new_results, task_to_edit))
                    conn.commit()
                    st.success("تم حفظ الاعتماد والنتائج في قاعدة البيانات الرسمية بنجاح.")
                    st.rerun()
                st.markdown("</div>", unsafe_allow_html=True)
            else:
                st.info("سجل المعاملات نظيف تماماً، لا توجد مهام حالية.")

        with tab3:
            st.markdown("<div class='sjc-card'>", unsafe_allow_html=True)
            st.subheader("رصد وتقييد معدلات الكفاءة والإنتاجية")
            employees = pd.read_sql_query("SELECT id, username FROM users WHERE role='موظف'", conn)
            if not employees.empty:
                emp_options_prod = {row['username']: row['id'] for index, row in employees.iterrows()}
                col1, col2, col3 = st.columns(3)
                with col1:
                    prod_emp = st.selectbox("الموظف المستهدف:", list(emp_options_prod.keys()), key="prod_emp")
                with col2:
                    prod_period = st.text_input("الفترة الزمنية للتقرير (مثال: الربع الأول 2026):")
                with col3:
                    prod_rate = st.number_input("معدل الإنتاج المحقق (%):", min_value=0.0, max_value=100.0, value=95.0, step=5.0)
                prod_notes = st.text_area("توصيات وملخص تقرير الأداء الوظيفي:")
                if st.button("حفظ التقييم السنوي/الدوري للموظف"):
                    if prod_period:
                        cursor.execute("INSERT INTO productivity (employee_id, period, rate, notes) VALUES (?, ?, ?, ?)",
                                       (emp_options_prod[prod_emp], prod_period, prod_rate, prod_notes))
                        conn.commit()
                        st.success(f"📊 تم تقييد وحفظ معدل إنتاج الموظف {prod_emp} لفترة {prod_period} في سجل الأداء.")
                    else:
                        st.error("الرجاء إدخال اسم وتفاصيل الفترة أولاً.")
            st.markdown("</div>", unsafe_allow_html=True)
            
            st.subheader("📋 السجل الشامل لكفاءة الكادر الوظيفي")
            prod_query = "SELECT productivity.id as 'رقم التقرير', users.username as 'الموظف', productivity.period as 'الفترة', productivity.rate as 'معدل الإنتاج (%)', productivity.notes as 'تقييم الإدارة' FROM productivity JOIN users ON productivity.employee_id = users.id"
            prod_df = pd.read_sql_query(prod_query, conn)
            if not prod_df.empty:
                st.dataframe(prod_df, use_container_width=True)

        with tab4:
            st.markdown("<div class='sjc-card'>", unsafe_allow_html=True)
            st.subheader("تسجيل وإنشاء حساب كادر جديد بالمنظومة")
            new_user = st.text_input("👤 اسم المستخدم للوظيف الجديد (بالإنجليزية):")
            new_pass = st.text_input("🔒 كلمة المرور المؤقتة للحساب:", type="password")
            if st.button("إصدار وتفعيل الحساب الوظيفي"):
                if new_user and new_pass:
                    try:
                        cursor.execute("INSERT INTO users (username, password, role) VALUES (?, ?, 'موظف')", (new_user, new_pass))
                        conn.commit()
                        st.success(f"✅ تم تفعيل حساب الموظف {new_user} بنجاح ويمكنه مباشرة العمل الآن.")
                    except sqlite3.IntegrityError:
                        st.error("اسم المستخدم هذا مسجل مسبقاً بالنظام.")
            st.markdown("</div>", unsafe_allow_html=True)

    # --- واجهة الموظف الملكية الفخمة ---
    elif st.session_state.role == "موظف":
        emp_tab1, emp_tab2 = st.tabs(["🏛️ جدول معاملاتي وأعمالي الحالية", "📈 بيان مستوى كفاءتي وإنتاجيتي"])
        
        with emp_tab1:
            query = "SELECT id, title as 'موضوع المعاملة', inputs as 'البيانات والمعطيات المرسلة', status as 'حالة المعاملة الحالية', results as 'النتيجة المعتمدة والتوجيهات' FROM tasks WHERE employee_id=?"
            my_tasks = pd.read_sql_query(query, conn, params=(st.session_state.user_id,))
            if not my_tasks.empty:
                for index, row in my_tasks.iterrows():
                    st.markdown(f"<div class='sjc-card'>", unsafe_allow_html=True)
                    st.markdown(f"<h3>🏛️ معاملة رقم {row['id']}: {row['موضوع المعاملة']}</h3>", unsafe_allow_html=True)
                    st.markdown(f"**الحالة المقيدة حالياً:** `{row['حالة المعاملة الحالية']}`")
                    st.markdown("---")
                    st.markdown("**📥 البيانات والمعطيات المسندة إليكم من قِبل الإدارة:**")
                    st.info(row['البيانات والمعطيات المرسلة'])
                    
                    st.markdown("**🏆 النتيجة وقرار الاعتماد النهائي:**")
                    if row['النتيجة المعتمدة والتوجيهات']:
                        st.success(row['النتيجة المعتمدة والتوجيهات'])
                    else:
                        st.warning("المعاملة قيد الفحص والمراجعة من قبل المسؤول لإصدار قرار الاعتماد والنتائج.")
                    
                    st.markdown("---")
                    emp_status_update = st.selectbox("تحديث حالتك التنفيذية لإخطار المسؤول:", ["قيد الانتظار", "قيد التنفيذ"], key=f"status_{row['id']}")
                    if st.button("تحديث وإرسال إشعار فوري للإدارة", key=f"btn_{row['id']}"):
                        cursor.execute("UPDATE tasks SET status=? WHERE id=?", (emp_status_update, row['id']))
                        conn.commit()
                        st.success("تم تحديث الحالة بنجاح وإشعار المنظومة الإدارية العليا.")
                        st.rerun()
                    st.markdown("</div>", unsafe_allow_html=True)
            else:
                st.info("لا توجد معاملات أو أعمال معلقة مسندة إليكم حالياً.")
                
        with emp_tab2:
            st.subheader("📈 بيان كفاءة الأداء الوظيفي الخاص بكم")
            my_prod_query = "SELECT period as 'الفترة الزمنية', rate as 'معدل الإنتاج المحقق (%)', notes as 'تقرير تقييم الأداء المعتمد' FROM productivity WHERE employee_id=?"
            my_prod_df = pd.read_sql_query(my_prod_query, conn, params=(st.session_state.user_id,))
            if not my_prod_df.empty:
                latest_prod = my_prod_df.iloc[-1]
                st.metric(label=f"معدل الإنتاج المعتمد المسجل لك عن فترة ({latest_prod['الفترة الزمنية']})", value=f"{latest_prod['معدل الإنتاج المحقق (%)']}%")
                st.markdown("---")
                st.dataframe(my_prod_df, use_container_width=True)
            else:
                st.info("لم يتم إدخال تقرير لمعدل إنتاجيتكم عن هذا الشهر أو الدورة الحالية بعد.")