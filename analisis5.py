import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from scipy.stats import shapiro, pearsonr, spearmanr

# ================== 3 LANGUAGE DICTIONARY ==================
lang_text = {
    "id": {
        "title": "Aplikasi Analisis Data Survei",
        "upload": "Upload File Excel",
        "desc_analysis": "Analisis Deskriptif",
        "assoc_analysis": "Analisis Asosiasi Dua Variabel",
        "select_var1": "Pilih Variabel Pertama",
        "select_var2": "Pilih Variabel Kedua",
        "select_visual": "Pilih Variabel untuk Visualisasi",
        "hist": "Histogram untuk variabel:",
        "box": "Boxplot untuk variabel:",
        "auto_method": "Metode Korelasi (Deteksi Otomatis)",
        "result": "Hasil Analisis",
        "conclusion": "Kesimpulan",
        "numeric_only": "Hanya variabel numerik digunakan untuk histogram dan boxplot.",
        "no_file": "Silakan upload file Excel.",
        "pearson_used": "Metode Pearson digunakan (data normal).",
        "spearman_used": "Metode Spearman digunakan (data tidak normal).",
        "corr_label": "Nilai Korelasi:",
        "p_label": "p-value:",
        "visual": "📈 Visualisasi",
        "normality_title": "Kedua variabel numerik",
        "normal_x": "Normalitas {x}: p = {p}",
        "method_label_normal": "Data normal → menggunakan Pearson Correlation",
        "method_label_non_normal": "Data tidak normal → menggunakan Spearman Correlation",
        "pearson_header": "PEARSON",
        "spearman_header": "SPEARMAN"
    },
    "en": {
        "title": "Survey Data Analysis Application",
        "upload": "Upload Excel File",
        "desc_analysis": "Descriptive Analysis",
        "assoc_analysis": "Two-Variable Association Analysis",
        "select_var1": "Select First Variable",
        "select_var2": "Select Second Variable",
        "select_visual": "Select Variable for Visualization",
        "hist": "Histogram for variable:",
        "box": "Boxplot for variable:",
        "auto_method": "Correlation Method (Auto Detection)",
        "result": "Analysis Result",
        "conclusion": "Conclusion",
        "numeric_only": "Only numeric variables used for histogram and boxplot.",
        "no_file": "Please upload an Excel file.",
        "pearson_used": "Pearson method applied (normal data).",
        "spearman_used": "Spearman method applied (non-normal data).",
        "corr_label": "Correlation value:",
        "p_label": "p-value:",
        "visual": "📈 Visualization",
        "normality_title": "Both variables are numeric",
        "normal_x": "Normality of {x}: p = {p}",
        "method_label_normal": "Normal data → using Pearson Correlation",
        "method_label_non_normal": "Non-normal data → using Spearman Correlation",
        "pearson_header": "PEARSON",
        "spearman_header": "SPEARMAN"
    },
    "cn": {
        "title": "调查数据分析应用程序",
        "upload": "上传 Excel 文件",
        "desc_analysis": "描述性分析",
        "assoc_analysis": "两个变量的关联分析",
        "select_var1": "选择第一个变量",
        "select_var2": "选择第二个变量",
        "select_visual": "选择要可视化的变量",
        "hist": "变量的直方图：",
        "box": "变量的箱线图：",
        "auto_method": "相关方法（自动检测）",
        "result": "分析结果",
        "conclusion": "结论",
        "numeric_only": "只有数值型变量用于直方图和箱线图。",
        "no_file": "请先上传 Excel 文件。",
        "pearson_used": "使用 Pearson 方法（正态数据）。",
        "spearman_used": "使用 Spearman 方法（非正态数据）。",
        "corr_label": "相关系数：",
        "p_label": "p值：",
        "visual": "📈 数据可视化",
        "normality_title": "两个变量均为数值型",
        "normal_x": "{x} 正态性检验: p = {p}",
        "method_label_normal": "正态数据 → 使用 Pearson 相关",
        "method_label_non_normal": "非正态数据 → 使用 Spearman 相关",
        "pearson_header": "皮尔逊相关 (PEARSON)",
        "spearman_header": "斯皮尔曼相关 (SPEARMAN)"
    }
}

# ================== PAGE CONFIG ==================
st.set_page_config(page_title="Survey Analyzer", layout="centered")

# ================== LANGUAGE SELECTOR ==================
lang = st.selectbox(
    "Choose Language / Pilih Bahasa / 选择语言",
    ("id", "en", "cn"),
    format_func=lambda x: {"id":"Indonesia 🇮🇩", "en":"English 🇬🇧", "cn":"中文 🇨🇳"}[x]
)

t = lang_text[lang]

# ================== COLOR THEME ==================
if lang == "id":
    primary = "#FDF6C2"
    accent = "#D4A017"
    soft = "#FFFBEA"
elif lang == "en":
    primary = "#FCE8EF"
    accent = "#C97A8A"
    soft = "#FFF5F9"
else:
    primary = "#E6F5EC"
    accent = "#7DAF9C"
    soft = "#F4FBF7"

# ================== CSS THEME ==================
st.markdown(f"""
<style>
    .main {{
        background-color: {soft};
    }}
    h1, h2, h3 {{
        color: {accent};
    }}
    .stButton>button {{
        background-color: {primary};
        color: black;
        border-radius: 8px;
    }}
</style>
""", unsafe_allow_html=True)

# ================== TITLE ==================
st.title(t["title"])

# ================== FILE UPLOADER ==================
uploaded_file = st.file_uploader(t["upload"], type=["xlsx", "xls"])

if uploaded_file:
    df = pd.read_excel(uploaded_file)
    numeric_df = df.select_dtypes(include=[np.number])

    st.write("### Data Preview")
    st.dataframe(df)

    st.write("###", t["desc_analysis"])
    st.dataframe(numeric_df.describe())

    # ========== VISUALIZATION ==========
    st.subheader(t["visual"])
    vis_var = st.selectbox(t["select_visual"], numeric_df.columns)

    st.write(f"### {t['hist']} {vis_var}")
    fig1, ax1 = plt.subplots()
    ax1.hist(numeric_df[vis_var], bins=10)
    st.pyplot(fig1)

    st.write(f"### {t['box']} {vis_var}")
    fig2, ax2 = plt.subplots()
    ax2.boxplot(numeric_df[vis_var].dropna())
    st.pyplot(fig2)

      # ========== ASSOCIATION ==========
    st.subheader(t["assoc_analysis"])

    var1 = st.selectbox(t["select_var1"], df.columns)
    var2 = st.selectbox(t["select_var2"], df.columns)

    if st.button("Run / Jalankan / 运行"):
        col1 = df[var1].dropna()
        col2 = df[var2].dropna()

        num1 = np.issubdtype(col1.dtype, np.number)
        num2 = np.issubdtype(col2.dtype, np.number)

        st.write(f"### 🔎 {t['normality_title']}")

        # Normality test only if numeric
        if num1:
            p1 = shapiro(col1).pvalue
            st.write(t["normal_x"].format(x=var1, p=f"{p1:.4f}"))
        else:
            p1 = 0

        if num2:
            p2 = shapiro(col2).pvalue
            st.write(t["normal_x"].format(x=var2, p=f"{p2:.4f}"))
        else:
            p2 = 0

        # Decide method
        use_pearson = num1 and num2 and p1 > 0.05 and p2 > 0.05

        if use_pearson:
            st.info(t["method_label_normal"])
            r, pval = pearsonr(col1, col2)
            st.subheader(t["pearson_header"])
        else:
            st.info(t["method_label_non_normal"])
            r, pval = spearmanr(col1, col2)
            st.subheader(t["spearman_header"])

        st.write(f"rho = **{r:.4f}**")
        st.write(f"p-value = **{pval:.4f}**")

        # ========= CONCLUSION SECTION =========
        st.write(f"### 📝 {t['conclusion']}")

        # Interpret strength
        abs_r = abs(r)
        if abs_r < 0.2:
            strength = {"id": "sangat lemah", "en": "very weak", "cn": "非常弱"}[lang]
        elif abs_r < 0.4:
            strength = {"id": "lemah", "en": "weak", "cn": "弱"}[lang]
        elif abs_r < 0.6:
            strength = {"id": "cukup kuat", "en": "moderate", "cn": "中等"}[lang]
        elif abs_r < 0.8:
            strength = {"id": "kuat", "en": "strong", "cn": "强"}[lang]
        else:
            strength = {"id": "sangat kuat", "en": "very strong", "cn": "非常强"}[lang]

        # Direction
        if r > 0:
            direction = {"id": "positif", "en": "positive", "cn": "正相关"}[lang]
        else:
            direction = {"id": "negatif", "en": "negative", "cn": "负相关"}[lang]

        # Significant?
        signif = pval < 0.05
        signif_text = {
            "id": "sehingga hubungan signifikan." if signif else "sehingga hubungan tidak signifikan.",
            "en": "so the relationship is significant." if signif else "so the relationship is not significant.",
            "cn": "因此具有显著性。" if signif else "因此不具有显著性。"
        }[lang]

        # Final sentence
        conclusion_text = {
            "id": f"Hasil menunjukkan korelasi {direction} dengan kekuatan {strength} (rho = {r:.4f}). Nilai p-value = {pval:.4f}, {signif_text}",
            "en": f"The results show a {direction} correlation with {strength} strength (rho = {r:.4f}). The p-value = {pval:.4f}, {signif_text}",
            "cn": f"结果显示为{direction}并且强度{strength}（rho = {r:.4f}）。p值 = {pval:.4f}，{signif_text}"
        }[lang]

        st.success(conclusion_text)
