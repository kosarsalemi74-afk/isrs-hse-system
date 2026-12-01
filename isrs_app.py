
import streamlit as st
import pandas as pd
import operator

def multiply(a, b):
    return operator.mul(a, b)

USER_DB = {
    "admin@isrs.com": "123456",
    "salemi@email.com": "123456"
}

def check_password():
    if "authenticated" not in st.session_state:
        st.session_state["authenticated"] = False
    if not st.session_state["authenticated"]:
        st.markdown("<br><br>", unsafe_allow_html=True)
        col1, col2, col3 = st.columns([1, 2, 1])
        with col2:
            st.markdown("<h2 style='text-align: center; color: #1e3d59; font-family: Tahoma;'>ورود به سامانه یکپارچه پایش</h2>", unsafe_allow_html=True)
            email = st.text_input("پست الکترونیک سازمانی")
            password = st.text_input("رمز عبور", type="password")
            if st.button("ورود به سامانه", use_container_width=True):
                if email in USER_DB and USER_DB[email] == password:
                    st.session_state["authenticated"] = True
                    st.rerun()
                else:
                    st.error("اطلاعات وارد شده صحیح نیست.")
        return False
    return True

st.set_page_config(page_title="سامانه پایش سلامت", layout="wide")

# CSS بسیار دقیق برای راست‌چین کردن محتوای کادرها و فونت جذاب
st.markdown("""
    <style>
    / تغییر فونت کلی و راست‌چین کردن /
    html, body, [data-testid="stAppViewContainer"], .main, div, p, h1, h2, h3, li, label {
        direction: rtl !important;
        text-align: right !important;
        font-family: 'Tahoma', 'Segoe UI', Arial, sans-serif !important;
    }

    / راست‌چین کردن اجباری محتوای داخل تمام کادرهای ورودی و لیست‌ها /
    input, select, textarea, [data-baseweb="input"], [data-baseweb="select"] {
        direction: rtl !important;
        text-align: right !important;
    }

    / استایل پس‌زمینه کل صفحه */
    .stApp {

        background-color: #eceff1 !important;
    }

    /* استایل سایدبار /
    div[data-testid="stSidebar"] {
        background-color: #1e3d59 !important;
        color: white !important;
    }
    div[data-testid="stSidebar"]  {
        color: white !important;
    }

    /* استایل کارت‌های نتایج /
    .stMetric { 
        background-color: #ffffff !important; 
        padding: 20px !important; 
        border-radius: 10px !important; 
        border-right: 6px solid #1e3d59 !important;
        box-shadow: 0px 4px 12px rgba(0,0,0,0.1) !important;
    }

    / استایل عناوین برای جذابیت بیشتر /
    h1 { font-size: 32px !important; font-weight: bold !important; color: #1e3d59 !important; }
    h2 { font-size: 24px !important; font-weight: bold !important; color: #1e3d59 !important; }
    h3 { font-size: 20px !important; color: #2a5a8a !important; }

    / استایل دکمه‌ها /
    .stButton>button { 
        background-color: #1e3d59 !important; 
        color: white !important; 
        font-weight: bold !important;
    }
    </style>
    """, unsafe_allow_html=True)

if check_password():
    menu = st.sidebar.selectbox("بخش‌های سامانه:", ["داشبورد پایش", "راهنمای استفاده", "فعال‌سازی و پشتیبانی"])

    if menu == "داشبورد پایش":
        st.title("سامانه یکپارچه پایش سلامت و تاب‌آوری تجهیزات")
        st.markdown("<h3 style='text-align: center;'>مرکز کنترل و ارزیابی ریسک عملیاتی</h3>", unsafe_allow_html=True)
        st.divider()

        st.sidebar.header("مدیریت داده‌های ورودی")
        input_method = st.sidebar.radio(
            "متد ثبت اطلاعات:",
            ["شبیه‌سازی سریع", "گزارش رسمی بازرسی", "بارگذاری فایل اکسل"]
        )

        if st.sidebar.button("خروج از حساب"):
            st.session_state["authenticated"] = False
            st.rerun()

        h1, h2, h3, h4 = 85, 70, 90, 60

        if input_method == "شبیه‌سازی سریع":
            h1 = st.sidebar.slider("درصد عملکرد فنی", 0, 100, h1)
            h2 = st.sidebar.slider("درصد سلامت فیزیکی", 0, 100, h2)
            h3 = st.sidebar.slider("درصد انضباط سرویس‌ها", 0, 100, h3)
            h4 = st.sidebar.slider("درصد کارایی حفاظتی", 0, 100, h4)

        elif input_method == "گزارش رسمی بازرسی":
            st.subheader("فرم ثبت بازرسی دوره‌ای")
            col_f1, col_f2 = st.columns(2)
            with col_f1:
                inspector = st.text_input("نام بازرس", key="t_insp")
                date = st.date_input("تاریخ بازرسی", key="t_date")
                asset_id = st.text_input("شناسه تجهیز", key="t_asset")
            with col_f2:
                status_map = {"عالی": 100, "خوب": 80, "متوسط": 60, "ضعیف": 40, "بحرانی": 20}
                st.markdown("ارزیابی فنی:*")

                c1, c2 = st.columns([2, 1])
                with c1: q1 = st.selectbox("عملکرد فنی:", list(status_map.keys()), key="s1")
                with c2: v1 = st.number_input("درصد", 0, 100, status_map[q1], key="n1")

                c3, c4 = st.columns([2, 1])
                with c3: q2 = st.selectbox("وضعیت فیزیکی:", list(status_map.keys()), key="s2")
                with c4: v2 = st.number_input("درصد", 0, 100, status_map[q2], key="n2")

                c5, c6 = st.columns([2, 1])
                with c5: q3 = st.selectbox("سرویس‌ها:", list(status_map.keys()), key="s3")
                with c6: v3 = st.number_input("درصد", 0, 100, status_map[q3], key="n3")

                c7, c8 = st.columns([2, 1])

                with c7: q4 = st.selectbox("سیستم‌های حفاظتی:", list(status_map.keys()), key="s4")
                with c8: v4 = st.number_input("درصد", 0, 100, status_map[q4], key="n4")
                h1, h2, h3, h4 = v1, v2, v3, v4

        elif input_method == "بارگذاری فایل اکسل":
            st.subheader("بارگذاری داده‌های انبوه")
            uploaded_file = st.file_uploader("انتخاب فایل", type=["csv", "xlsx"])
            if uploaded_file: st.success("فایل با موفقیت بارگذاری شد.")

        st.sidebar.divider()
        st.sidebar.header("شبیه‌ساز سناریوهای بحران")
        scenario = st.sidebar.selectbox("انتخاب سناریو:", ["عادی", "قطع برق", "نشت سوخت", "نوسان فشار"])
        hi_score = multiply(h1, 0.4) + multiply(h2, 0.3) + multiply(h3, 0.2) + multiply(h4, 0.1)
        impact_values = {"عادی": 1.0, "قطع برق": 0.4, "نشت سوخت": 0.3, "نوسان فشار": 0.5}
        ri_score = multiply(multiply(hi_score, impact_values[scenario]), (0.5 + (h4 / 200.0)))

        st.divider()
        col1, col2 = st.columns(2)
        with col1:
            st.metric(label="شاخص سلامت کل", value=f"{hi_score:.1f}%")
            if hi_score < 50: st.error("وضعیت بحرانی")
            else: st.success("وضعیت مطلوب")
        with col2:
            st.metric(label="شاخص تاب‌آوری", value=f"{ri_score:.1f}%")
            if ri_score < 40: st.error("ریسک بالا")
            else: st.success("تاب‌آوری مناسب")

        st.subheader("تحلیل توزیع سلامت پارامترها")
        df_res = pd.DataFrame({'پارامتر': ['عملکرد', 'فیزیکی', 'سرویس', 'حفاظت'], 'مقدار': [h1, h2, h3, h4]})
        st.bar_chart(df_res.set_index('پارامتر'))

    elif menu == "راهنمای استفاده":
        # استفاده از div برای اجبار به راست‌چین بودن محتوا
        st.markdown("""
            <div style='background-color: white; padding: 30px; border-radius: 15px; border-right: 10px solid #1e3d59; direction: rtl; text-align: right;'>
                <h1 style='color: #1e3d59;'>راهنمای جامع سامانه</h1>
                <p style='font-size: 18px;'>این سامانه جهت پایش وضعیت سلامت تجهیزات و پیش‌بینی میزان تاب‌آوری آن‌ها در برابر بحران‌های احتمالی طراحی شده است.</p>
                <hr>
                <h3>۱. نحوه ورود داده‌ها:</h3>
                <p>در بخش <b>شبیه‌سازی سریع</b>، می‌توانید با تغییر اسلایدرها، اثر هر پارامتر را روی نتایج مشاهده کنید.</p>
                <p>در بخش <b>گزارش رسمی</b>، داده‌های استخراج شده از بازرسی‌های میدانی را وارد نمایید.</p>
                <br>
                <h3>۲. تفسیر نتایج:</h3>
                <p><b>شاخص سلامت:</b> نشان‌دهنده وضعیت فعلی تجهیز در شرایط عادی است.</p>
                <p><b>شاخص تاب‌آوری:</b> نشان می‌دهد تجهیز در صورت وقوع بحران، تا چه حد قادر به حفظ عملکرد خود است.</p>
            </div>
            """, unsafe_allow_html=True)

    elif menu == "فعال‌سازی و پشتیبانی":
        st.markdown("""
            <div style='background-color: white; padding: 30px; border-radius: 15px; border-right: 10px solid #1e3d59; direction: rtl; text-align: right;'>
                <h1 style='color: #1e3d59;'>مدیریت فعال‌سازی و دسترسی</h1>
                <p style='font-size: 18px;'>جهت فعال‌سازی دسترسی کاربران جدید، مراحل زیر را دنبال نمایید:</p>
                <ol>

                    <li>ارسال درخواست حاوی پست الکترونیک سازمانی به مدیریت سیستم.</li>
                    <li>تایید صلاحیت توسط واحد ایمنی و بهداشت محیط.</li>
                    <li>دریافت رمز عبور اولیه از طریق ایمیل.</li>
                </ol>
                <br>
                <h3>پشتیبانی فنی:</h3>
                <p>در صورت بروز هرگونه خطا، با مدیریت سامانه تماس بگیرید.</p>
            </div>
            """, unsafe_allow_html=True)