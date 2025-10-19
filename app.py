# app.py dosyasının TÜM HATALARI GİDERİLMİŞ NİHAİ KODU

import streamlit as st
import pandas as pd
import plotly.express as px
from fpdf import FPDF
import locale
import datetime
import os

# --- UYGULAMA SABİTLERİ VE AYARLARI ---
COMPANY_INFO = { "name": "Suniva Global Kozmetik Limited Şirketi", "email": "info@sunivaglobal.com", "address": "Hamidiye Mahallesi Gazi Sokak No:7 Kağıthane İstanbul" }
LOGIN_CREDENTIALS = { "username": "suniva", "password": "suniva123" }
try:
    locale.setlocale(locale.LC_ALL, 'tr_TR.UTF-8')
except locale.Error:
    pass

# ==============================================================================
# MERKEZİ ÜRÜN VERİ TABANI
# ==============================================================================
PRODUCT_DATA = [
    {"id": "pro_bulasik_deterjan", "name": "Endüstriyel Bulaşık Mak. Deterjanı (X1)", "category": "Proline", "group": "Kimyasal", "market_price": 60.0, "our_price": 84.0, "consumption_logic": "makine", "consumption_factor": 1.0, "concentration_ratio": 1, "unit": "Litre"},
    {"id": "pro_bulasik_parlatici", "name": "Endüstriyel Bulaşık Mak. Parlatıcısı (X2)", "category": "Proline", "group": "Kimyasal", "market_price": 60.0, "our_price": 84.0, "consumption_logic": "makine", "consumption_factor": 0.2, "concentration_ratio": 1, "unit": "Litre"},
    {"id": "pro_bulasik_deterjan_eko", "name": "Endüstriyel Bulaşık Mak. Deterjanı EKO (X1E)", "category": "Proline", "group": "Kimyasal", "market_price": 55.0, "our_price": 50.0, "consumption_logic": "makine", "consumption_factor": 1.0, "concentration_ratio": 1, "unit": "Litre"},
    {"id": "pro_bulasik_parlatici_eko", "name": "Endüstriyel Bulaşık Mak. Parlatıcısı EKO (X2E)", "category": "Proline", "group": "Kimyasal", "market_price": 55.0, "our_price": 54.0, "consumption_logic": "makine", "consumption_factor": 0.2, "concentration_ratio": 1, "unit": "Litre"},
    {"id": "pro_bardak_deterjan", "name": "Endüstriyel Bardak Yıkama Deterjanı (X3G)", "category": "Proline", "group": "Kimyasal", "market_price": 65.0, "our_price": 84.0, "consumption_logic": "makine", "consumption_factor": 1.0, "concentration_ratio": 1, "unit": "Litre"},
    {"id": "pro_kirec_sokucu", "name": "Endüstriyel Bulaşık Mak. Kireç Sökücü (X4)", "category": "Proline", "group": "Kimyasal", "market_price": 80.0, "our_price": 72.0, "consumption_logic": "periyodik", "periodic_logic": {"days": 7, "dosage_ml": 100}, "unit": "Litre"},
    {"id": "pro_on_daldirma", "name": "Ön Daldırma Sıvısı (X5)", "category": "Proline", "group": "Kimyasal", "market_price": 70.0, "our_price": 12.96, "consumption_logic": "musteri", "consumption_factor": 2.0, "concentration_ratio": 1, "unit": "Litre"},
    {"id": "power_elde_bulasik", "name": "Elde Bulaşık Deterjanı (G1)", "category": "Powerline", "group": "Kimyasal", "market_price": 35.0, "our_price": 11.52, "consumption_logic": "musteri", "consumption_factor": 1.5, "concentration_ratio": 1, "unit": "Litre"},
    {"id": "power_sokucu", "name": "Yağ Sökücü (O1) (Konsantre 1:5)", "category": "Powerline", "group": "Kimyasal", "market_price": 90.0, "our_price": 21.60, "consumption_logic": "mutfak_alan", "consumption_factor": 1.5, "concentration_ratio": 5, "unit": "Litre"},
    {"id": "power_yuzey_temizlik", "name": "Yüzey Temizlik (M1C) (Konsantre 1:5)", "category": "Powerline", "group": "Kimyasal", "market_price": 50.0, "our_price": 18.00, "consumption_logic": "alan", "consumption_factor": 2.5, "concentration_ratio": 5, "unit": "Litre"},
    {"id": "power_genel_temizlik", "name": "Kıvamlı Genel Temizlik (M2C) (Konsantre 1:5)", "category": "Powerline", "group": "Kimyasal", "market_price": 55.0, "our_price": 19.44, "consumption_logic": "alan", "consumption_factor": 2.0, "concentration_ratio": 5, "unit": "Litre"},
    {"id": "power_tuvalet_fayans", "name": "Tuvalet Fayans Temizlik (W1C) (Konsantre 1:5)", "category": "Powerline", "group": "Kimyasal", "market_price": 75.0, "our_price": 20.16, "consumption_logic": "musteri", "consumption_factor": 2.0, "concentration_ratio": 5, "unit": "Litre"},
    {"id": "power_rac1_zemin", "name": "Otomatik Zemin Mak. Deterjanı (RAC1) (Konsantre 1:5)", "category": "Powerline", "group": "Kimyasal", "market_price": 50.0, "our_price": 18.72, "consumption_logic": "alan", "consumption_factor": 3.0, "concentration_ratio": 5, "unit": "Litre"},
    {"id": "care_sivi_sabun", "name": "Sıvı El Sabunu (F2)", "category": "Careline", "group": "Kimyasal", "market_price": 35.0, "our_price": 48.0, "consumption_logic": "musteri", "consumption_factor": 1.5, "concentration_ratio": 1, "unit": "Litre"},
    {"id": "care_kopuk_sabun", "name": "Sıvı Köpük El Sabunu (F1) (Konsantre 1:2)", "category": "Careline", "group": "Kimyasal", "market_price": 50.0, "our_price": 57.0, "consumption_logic": "musteri", "consumption_factor": 1.0, "concentration_ratio": 2, "unit": "Litre"},
    {"id": "care_cam_temizleme", "name": "Cam Temizleme (C1C) (Konsantre 1:5)", "category": "Careline", "group": "Kimyasal", "market_price": 60.0, "our_price": 51.0, "consumption_logic": "alan", "consumption_factor": 0.5, "concentration_ratio": 5, "unit": "Litre"},
    {"id": "care_oda_parfumu", "name": "Salon ve Oda Parfümü (P1)", "category": "Careline", "group": "Kimyasal", "market_price": 150.0, "our_price": 324.0, "consumption_logic": "alan", "consumption_factor": 0.2, "concentration_ratio": 1, "unit": "Litre"},
    {"id": "kagit_havlu", "name": "Z Katlama Havlu (200'lü Paket)", "category": "Kağıt Ürünleri", "group": "Sarf", "market_price": 30.0, "our_price": 30.0, "consumption_logic": "musteri", "consumption_factor": 0.02, "concentration_ratio": 1, "unit": "Paket"},
    {"id": "tuvalet_kagidi", "name": "Tuvalet Kağıdı (Rulo)", "category": "Kağıt Ürünleri", "group": "Sarf", "market_price": 40.0, "our_price": 40.0, "consumption_logic": "musteri", "consumption_factor": 0.025, "concentration_ratio": 1, "unit": "Rulo"},
    {"id": "kahve_temizleyici", "name": "Kahve Makinesi Temizleyici (Konsantre 1:10)", "category": "Diğer Ürünler", "group": "Kimyasal", "market_price": 500.0, "our_price": 800.0, "consumption_logic": "periyodik", "periodic_logic": {"days": 2, "dosage_ml": 50}, "concentration_ratio": 10, "unit": "Litre"},
    {"id": "cop_poseti", "name": "Çöp Poşeti", "category": "Diğer Ürünler", "group": "Sarf", "market_price": 3.0, "our_price": 3.0, "consumption_logic": "musteri", "consumption_factor": 0.01, "concentration_ratio": 1, "unit": "Adet"},
]

# ==============================================================================
# YARDIMCI FONKSİYONLAR
# ==============================================================================
class PDF(FPDF):
    def header(self):
        self.add_font('DejaVu', '', 'DejaVuSans.ttf', uni=True)
        if self.page_no() == 1:
            try: self.image('logo.png', 10, 8, 33)
            except Exception: pass
            self.set_font('DejaVu', '', 15)
            self.cell(0, 10, 'Maliyet Analizi ve Tasarruf Raporu', 0, 1, 'C')
            self.ln(15)
        else:
            self.set_font('DejaVu', '', 12)
            self.cell(0, 10, 'Maliyet Analizi ve Tasarruf Raporu', 0, 1, 'C')
            self.ln(5)

    def footer(self):
        self.set_y(-15)
        self.set_font('DejaVu', '', 8)
        self.cell(0, 10, f'Sayfa {self.page_no()}', 0, 0, 'C')
        self.set_y(-15)
        self.set_font('DejaVu', '', 9)
        self.cell(0, 10, COMPANY_INFO["name"], 0, 0, 'L')

def create_pdf_report(report_data, df_dokum, chart_path):
    pdf = PDF()
    pdf.add_page()
    pdf.set_font('DejaVu', '', 18)
    pdf.multi_cell(0, 8, report_data['customer_name'], 0, 'C')
    pdf.set_font('DejaVu', '', 11)
    if report_data['contact_person']:
        pdf.cell(0, 8, f"Yetkili: {report_data['contact_person']}", 0, 1, 'C')
    pdf.ln(5)
    pdf.set_font('DejaVu', '', 10)
    pdf.cell(0, 6, f"Raporu Hazırlayan: {report_data['sales_rep_name']}", 0, 1, 'L')
    pdf.cell(0, 6, f"İletişim: {report_data['sales_rep_phone']}", 0, 1, 'L')
    pdf.cell(0, 6, f"Rapor Tarihi: {report_data['date']}", 0, 1, 'L')
    pdf.ln(8)
    pdf.set_font('DejaVu', '', 12)
    pdf.cell(0, 8, "Analiz Özeti:", 0, 1, "L")
    pdf.set_font('DejaVu', '', 10)
    pdf.cell(0, 6, f"- Mevcut Aylık Toplam Harcama: {report_data['total_market_str']} TL", 0, 1)
    pdf.cell(0, 6, f"- Suniva Global ile Aylık Toplam Harcama: {report_data['total_our_str']} TL", 0, 1)
    pdf.ln(4)
    pdf.set_font('DejaVu', '', 14)
    pdf.set_fill_color(230, 255, 230)
    pdf.cell(0, 10, f"YILLIK TOPLAM TAHMINI TASARRUF: {report_data['yearly_saving_str']} TL", 1, 1, 'C', True)
    pdf.ln(10)
    pdf.set_font('DejaVu', '', 12)
    pdf.cell(0, 10, "Ürün Bazında Detaylı Döküm (Aylık):", 0, 1, "L")
    pdf.set_font('DejaVu', '', 9)
    col_widths = {'Ürün Adı': 70, 'Grup': 25, 'Mevcut Maliyet (₺)': 30, 'Yeni Maliyet (₺)': 30, 'Tasarruf (₺)': 30}
    line_height = 8
    
    for col_name, width in col_widths.items():
        pdf.cell(width, line_height, col_name, 1, 0, 'C')
    pdf.ln()

    for _, row in df_dokum.iterrows():
        start_y = pdf.get_y()
        pdf.multi_cell(col_widths['Ürün Adı'], line_height/2, row['Ürün Adı'], 1, 'L')
        end_y = pdf.get_y()
        pdf.set_xy(pdf.get_x() + col_widths['Ürün Adı'], start_y)
        
        row_height = end_y - start_y
        
        pdf.multi_cell(col_widths['Grup'], row_height, row['Grup'], 1, 'C')
        pdf.set_xy(pdf.get_x() + col_widths['Ürün Adı'] + col_widths['Grup'], start_y)
        
        pdf.multi_cell(col_widths['Mevcut Maliyet (₺)'], row_height, f"{locale.format_string('%.2f', row['Mevcut Maliyet (₺)'], grouping=True)}", 1, 'R')
        pdf.set_xy(pdf.get_x() + col_widths['Ürün Adı'] + col_widths['Grup'] + col_widths['Mevcut Maliyet (₺)'], start_y)
        
        pdf.multi_cell(col_widths['Yeni Maliyet (₺)'], row_height, f"{locale.format_string('%.2f', row['Yeni Maliyet (₺)'], grouping=True)}", 1, 'R')
        pdf.set_xy(pdf.get_x() + col_widths['Ürün Adı'] + col_widths['Grup'] + col_widths['Mevcut Maliyet (₺)'] + col_widths['Yeni Maliyet (₺)'], start_y)

        pdf.multi_cell(col_widths['Tasarruf (₺)'], row_height, f"{locale.format_string('%.2f', row['Tasarruf (₺)'], grouping=True)}", 1, 'R')
        pdf.set_y(end_y)
        
    pdf.ln(10)
    if chart_path and os.path.exists(chart_path):
        if pdf.get_y() > 180:
            pdf.add_page()
        pdf.set_font('DejaVu', '', 12)
        pdf.cell(0, 10, "Maliyet Dağılım Grafiği:", 0, 1, "L")
        pdf.image(chart_path, x=10, y=pdf.get_y(), w=190)
    return bytes(pdf.output())

def aylik_maliyet_hesapla(girdiler, secilen_urunler_ve_fiyatlari):
    gun_sayisi = girdiler["calisma_gunu_sayisi"]
    musteri_sayisi = girdiler['gunluk_musteri_sayisi']
    sonuclar = {}
    for urun in secilen_urunler_ve_fiyatlari:
        market_maliyet, bizim_maliyetimiz = 0, 0
        
        # Katsayıları Gelişmiş Ayarlardan oku
        temp_urun = urun.copy()
        if urun['id'] == 'care_sivi_sabun': temp_urun['consumption_factor'] = girdiler['katsayi_sabun']
        if urun['id'] == 'power_yuzey_temizlik': temp_urun['consumption_factor'] = girdiler['katsayi_yuzey']
        if urun['id'] == 'cop_poseti': temp_urun['consumption_factor'] = girdiler['katsayi_cop'] / 100
        if urun['id'] == 'pro_on_daldirma': temp_urun['consumption_factor'] = girdiler['katsayi_ondaldirma']
        if urun['id'] == 'tuvalet_kagidi': temp_urun['consumption_factor'] = girdiler['katsayi_tuvalet_kagidi'] / 100
        if urun['id'] == 'kagit_havlu': temp_urun['consumption_factor'] = girdiler['katsayi_kagit_havlu'] / 100
        urun = temp_urun
        
        if urun.get('unit', 'Litre') == 'Litre':
            aylik_kullanim_litre = 0
            if urun['consumption_logic'] == 'alan': aylik_kullanim_litre = (girdiler['toplam_alan_m2'] * urun['consumption_factor'] * gun_sayisi) / 1000
            elif urun['consumption_logic'] == 'mutfak_alan': aylik_kullanim_litre = (girdiler['mutfak_buyuklugu_m2'] * urun['consumption_factor'] * gun_sayisi) / 1000
            elif urun['consumption_logic'] == 'musteri': aylik_kullanim_litre = (musteri_sayisi * urun['consumption_factor'] * gun_sayisi) / 1000
            elif urun['consumption_logic'] == 'makine': aylik_kullanim_litre = (girdiler['gunluk_makine_calistirma'] * girdiler['deterjan_dozaji_ml'] * urun['consumption_factor'] * gun_sayisi) / 1000
            elif urun['consumption_logic'] == 'periyodik': aylik_kullanim_litre = ((gun_sayisi / urun['periodic_logic']['days']) * urun['periodic_logic']['dosage_ml']) / 1000
            market_maliyet = aylik_kullanim_litre * urun['market_price']
            kullanilan_konsantre_litre = aylik_kullanim_litre / urun.get('concentration_ratio', 1)
            bizim_maliyetimiz = kullanilan_konsantre_litre * urun['our_price']
        else:
            aylik_kullanim_adet = (musteri_sayisi * urun['consumption_factor']) * gun_sayisi
            market_maliyet = aylik_kullanim_adet * urun['market_price']
            bizim_maliyetimiz = aylik_kullanim_adet * urun['our_price']
        sonuclar[urun['id']] = {'name': urun['name'], 'group': urun['group'], 'market_cost': market_maliyet, 'our_cost': bizim_maliyetimiz}
    return sonuclar

def check_password():
    if "password_correct" not in st.session_state: st.session_state.password_correct = False
    if not st.session_state.password_correct:
        st.title("Engell Tasarruf Sihirbazı")
        st.image("logo.png", width=200)
        username = st.text_input("Kullanıcı Adı")
        password = st.text_input("Şifre", type="password")
        if st.button("Giriş Yap"):
            if username == LOGIN_CREDENTIALS["username"] and password == LOGIN_CREDENTIALS["password"]:
                st.session_state.password_correct = True
                st.rerun()
            else: st.error("Kullanıcı adı veya şifre hatalı.")
    return st.session_state.password_correct

if not check_password():
    st.stop()

# ==============================================================================
# ANA UYGULAMA
# ==============================================================================
st.set_page_config(page_title="Engell Tasarruf Sihirbazı", layout="wide")

def initialize_session_state():
    if "step" not in st.session_state: st.session_state.step = "data_input"
    defaults = {
        "isletme_tipi": "Restoran", "gunluk_fis_sayisi": 125, "takeaway_orani": 20,
        "oda_sayisi": 50, "doluluk_orani": 80, "makine_tipi": "Giydirme Tip",
        "gunluk_makine_calistirma": 30, "deterjan_dozaji_ml": 30,
        "mutfak_buyuklugu_m2": 20, "toplam_alan_m2": 110, "masa_sayisi": 0,
        "calisma_gunu_sayisi": 30, "customer_name": "", "contact_person": "",
        "sales_rep_name": "", "sales_rep_phone": "", "secilen_urun_idler": [],
        "katsayi_sabun": 1.5, "katsayi_yuzey": 2.5, "katsayi_cop": 1.0, "katsayi_masa": 4.5,
        "katsayi_ondaldirma": 2.0, "katsayi_kagit_havlu": 2.0, "katsayi_tuvalet_kagidi": 2.5
    }
    for key, value in defaults.items():
        if key not in st.session_state: st.session_state[key] = value
    for urun in PRODUCT_DATA:
        if f"select_{urun['id']}" not in st.session_state: st.session_state[f"select_{urun['id']}"] = False
        if f"market_{urun['id']}" not in st.session_state: st.session_state[f"market_{urun['id']}"] = urun['market_price']
        if f"our_{urun['id']}" not in st.session_state: st.session_state[f"our_{urun['id']}"] = urun['our_price']

def process_and_show_results():
    st.session_state.step = "show_results"

initialize_session_state()

if st.session_state.step == "data_input":
    st.title("🧙‍♂️ Engell Tasarruf Sihirbazı")
    st.info("Lütfen aşağıdaki adımları takip ederek müşteri bilgilerini girin ve analizi oluşturun.")
    
    input_tabs = st.tabs(["**1. Müşteri & İşletme Bilgileri**", "**2. Ürün Seçimi & Fiyatlar**", "**3. Gelişmiş Ayarlar**"])

    with input_tabs[0]:
        col1, col2 = st.columns(2)
        with col1:
            st.subheader("Rapor Bilgileri")
            st.text_input("Müşteri Adı / Unvanı", key="customer_name")
            st.text_input("Yetkili Kişi", key="contact_person")
            st.text_input("Satış Temsilcisi Adı", key="sales_rep_name")
            st.text_input("Satış Temsilcisi Telefon", key="sales_rep_phone")
        with col2:
            st.subheader("İşletme Profili")
            isletme_tipi = st.selectbox("İşletme Tipi", ["Restoran", "Kafe", "Otel", "Catering"], key="isletme_tipi")
            if isletme_tipi == 'Kafe':
                st.number_input("Günlük Ortalama Fiş Sayısı", min_value=0, key="gunluk_fis_sayisi")
                st.slider("Takeaway Oranı (%)", 0, 100, key="takeaway_orani")
            elif isletme_tipi == 'Otel':
                st.number_input("Oda Sayısı", min_value=1, key="oda_sayisi")
                st.slider("Ortalama Doluluk Oranı (%)", 0, 100, key="doluluk_orani")
            else:
                st.number_input("Günlük Ortalama Fiş Sayısı", min_value=0, key="gunluk_fis_sayisi")
            st.selectbox("Bulaşık Makinesi Tipi", ["Giydirme Tip", "Tezgah Altı"], key="makine_tipi")
            st.number_input("Günlük Bulaşık Makinesi Çalıştırma Sayısı", min_value=0, key="gunluk_makine_calistirma")
            st.slider("Makine Başına Deterjan Dozajı (ml)", 10, 100, key="deterjan_dozaji_ml")
            st.number_input("Mutfak Büyüklüğü (m²)", min_value=0, key="mutfak_buyuklugu_m2")
            st.number_input("Toplam Alan (m²)", min_value=0, key="toplam_alan_m2")
            st.number_input("Veya Masa Sayısı", min_value=0, key="masa_sayisi")
            st.slider("Aylık Çalışma Günü Sayısı", 1, 31, key="calisma_gunu_sayisi")

    with input_tabs[1]:
        col3, col4 = st.columns([1, 2])
        with col3:
            st.subheader("Hesaplanacak Ürünler")
            kategoriler = ["Proline", "Powerline", "Careline", "Kağıt Ürünleri", "Diğer Ürünler"]
            for kategori in kategoriler:
                with st.expander(kategori, expanded=True):
                    for urun in PRODUCT_DATA:
                        if urun['category'] == kategori:
                            st.checkbox(urun['name'], key=f"select_{urun['id']}")
        with col4:
            st.subheader("Fiyat Bilgileri (Birim Başına ₺)")
            secilen_urun_idler = [p['id'] for p in PRODUCT_DATA if st.session_state.get(f"select_{p['id']}")]
            if not secilen_urun_idler:
                st.info("← Lütfen sol taraftaki listeden en az bir ürün seçerek başlayın.")
            else:
                for urun_id in secilen_urun_idler:
                    urun = next((p for p in PRODUCT_DATA if p['id'] == urun_id), None)
                    price_col1, price_col2 = st.columns(2)
                    price_col1.number_input(f"Piyasa Fiyatı ({urun['name']})", value=st.session_state[f"market_{urun_id}"], step=0.1, format="%.2f", key=f"market_{urun_id}")
                    price_col2.number_input(f"Bizim Fiyatımız ({urun['name']})", value=st.session_state[f"our_{urun_id}"], step=0.1, format="%.2f", key=f"our_{urun_id}")
    
    with input_tabs[2]:
        st.subheader("Gelişmiş Analiz ve Varsayım Ayarları")
        st.number_input("Gelecek Yıl Beklenen Büyüme Oranı (%)", value=0, min_value=0, max_value=200, key="buyume_orani")
        st.text_input("Karşılaştırılacak Rakip Marka Adı", key="rakip_marka")
        with st.expander("Tüketim Katsayıları (İnce Ayar)", expanded=False):
            st.slider("Masa Başına Alan Varsayımı (m²)", 2.0, 10.0, 4.5, 0.5, key="katsayi_masa")
            st.slider("Müşteri Başına Sıvı Sabun Tüketimi (ml)", 0.1, 5.0, 1.5, 0.1, key="katsayi_sabun")
            st.slider("m² Başına Yüzey Temizleyici Tüketimi (ml)", 0.1, 10.0, 2.5, 0.1, key="katsayi_yuzey")
            st.slider("Müşteri Başına Ön Daldırma Sıvısı Tüketimi (ml)", 0.1, 10.0, 2.0, 0.1, key="katsayi_ondaldirma")
            st.slider("100 Müşteri Başına Tuvalet Kağıdı (Rulo)", 0.5, 10.0, 2.5, 0.5, key="katsayi_tuvalet_kagidi")
            st.slider("100 Müşteri Başına Z Katlama Havlu (Paket)", 0.5, 10.0, 2.0, 0.5, key="katsayi_kagit_havlu")
            st.slider("100 Müşteri Başına Çöp Poşeti Tüketimi (Adet)", 0.1, 5.0, 1.0, 0.1, key="katsayi_cop")
    
    st.markdown("---")
    st.button("Analizi Oluştur ve Sonuçları Göster", type="primary", use_container_width=True, on_click=process_and_show_results)

elif st.session_state.step == "show_results":
    secilen_urun_idler = [p['id'] for p in PRODUCT_DATA if st.session_state.get(f"select_{p['id']}")]
    if not secilen_urun_idler:
        st.warning("Hiç ürün seçilmedi. Lütfen ayarlar ekranına geri dönüp en az bir ürün seçin.")
        if st.button("Ayarlara Geri Dön"):
            st.session_state.step = "data_input"
            st.rerun()
        st.stop()
        
    isletme_tipi = st.session_state.isletme_tipi
    if isletme_tipi == 'Kafe':
        musteri_katsayisi = 2.5 - (st.session_state.takeaway_orani / 100.0) * (2.5 - 1.0)
        hesaplanan_musteri_sayisi = st.session_state.gunluk_fis_sayisi * musteri_katsayisi
        ana_profil_metrigi = f"Müşteri Sayısı: ~{int(hesaplanan_musteri_sayisi)} | Takeaway: %{st.session_state.takeaway_orani}"
    elif isletme_tipi == 'Otel':
        hesaplanan_musteri_sayisi = st.session_state.oda_sayisi * (st.session_state.doluluk_orani / 100.0) * 2.0
        ana_profil_metrigi = f"Oda Sayısı: {st.session_state.oda_sayisi} | Doluluk: %{st.session_state.doluluk_orani}"
    else:
        hesaplanan_musteri_sayisi = st.session_state.gunluk_fis_sayisi * 2.0
        ana_profil_metrigi = f"Müşteri Sayısı: ~{int(hesaplanan_musteri_sayisi)}"

    hesaplanacak_toplam_alan = st.session_state.toplam_alan_m2
    if (st.session_state.toplam_alan_m2 == 0) and (st.session_state.masa_sayisi > 0):
        hesaplanacak_toplam_alan = st.session_state.masa_sayisi * st.session_state.katsayi_masa
    
    isletme_girdileri = {"toplam_alan_m2": hesaplanacak_toplam_alan, "mutfak_buyuklugu_m2": st.session_state.mutfak_buyuklugu_m2, "gunluk_musteri_sayisi": hesaplanan_musteri_sayisi, "gunluk_makine_calistirma": st.session_state.gunluk_makine_calistirma, "deterjan_dozaji_ml": st.session_state.deterjan_dozaji_ml, "calisma_gunu_sayisi": st.session_state.calisma_gunu_sayisi, "katsayi_sabun": st.session_state.katsayi_sabun, "katsayi_yuzey": st.session_state.katsayi_yuzey, "katsayi_cop": st.session_state.katsayi_cop, "katsayi_ondaldirma": st.session_state.katsayi_ondaldirma, "katsayi_kagit_havlu": st.session_state.katsayi_kagit_havlu, "katsayi_tuvalet_kagidi": st.session_state.katsayi_tuvalet_kagidi}
    
    secilen_urunler_ve_fiyatlari = []
    for urun_id in secilen_urun_idler:
        urun = next((p for p in PRODUCT_DATA if p['id'] == urun_id), None).copy()
        urun['market_price'] = st.session_state.get(f"market_{urun_id}", urun['market_price'])
        urun['our_price'] = st.session_state.get(f"our_{urun_id}", urun['our_price'])
        secilen_urunler_ve_fiyatlari.append(urun)

    st.title("📊 Analiz Sonuçları")
    st.markdown(f"**Profil:** {isletme_tipi} | **{ana_profil_metrigi}** | **Alan:** {int(hesaplanacak_toplam_alan)} m²")

    hesaplama_sonuclari = aylik_maliyet_hesapla(isletme_girdileri, secilen_urunler_ve_fiyatlari)
    
    df_dokum = pd.DataFrame([{'Ürün Adı': v['name'], 'Grup': v['group'], 'Mevcut Maliyet (₺)': v['market_cost'], 'Yeni Maliyet (₺)': v['our_cost']} for v in hesaplama_sonuclari.values()])
    df_dokum['Tasarruf (₺)'] = df_dokum['Mevcut Maliyet (₺)'] - df_dokum['Yeni Maliyet (₺)']
    
    kimyasal_df = df_dokum[df_dokum['Grup'] == 'Kimyasal']
    sarf_df = df_dokum[df_dokum['Grup'] == 'Sarf']

    kimyasal_tasarruf = kimyasal_df['Tasarruf (₺)'].sum()
    kimyasal_mevcut_maliyet = kimyasal_df['Mevcut Maliyet (₺)'].sum()
    kimyasal_tasarruf_orani = (kimyasal_tasarruf / kimyasal_mevcut_maliyet * 100) if kimyasal_mevcut_maliyet > 0 else 0

    sarf_mevcut_maliyet = sarf_df['Mevcut Maliyet (₺)'].sum()
    sarf_yeni_maliyet = sarf_df['Yeni Maliyet (₺)'].sum()
    yillik_tasarruf = df_dokum['Tasarruf (₺)'].sum() * 12

    result_tabs = st.tabs(["📊 **Sonuç Özeti**", "📄 **Detaylı Döküm**", "📈 **Maliyet Dağılım Grafikleri**"])
    with result_tabs[0]:
        st.header("Genel Bakış")
        st.success(f"**Ana Kimyasal Ürünlerdeki Yıllık Tasarrufunuz: {locale.format_string('%.2f', kimyasal_tasarruf * 12, grouping=True)} ₺ (%{kimyasal_tasarruf_orani:.2f})**")
        if not sarf_df.empty:
            st.info(f"**Tamamlayıcı Sarf Malzemeleri Aylık Maliyet Durumu:** Mevcut: {locale.format_string('%.2f', sarf_mevcut_maliyet, grouping=True)} ₺ → Yeni: {locale.format_string('%.2f', sarf_yeni_maliyet, grouping=True)} ₺")
        st.metric("Tüm Ürünlerdeki Toplam Yıllık Tasarruf", f"{locale.format_string('%.2f', yillik_tasarruf, grouping=True)} ₺")

        if st.session_state.customer_name:
            df_melted = df_dokum.melt(id_vars=['Ürün Adı', 'Grup'], value_vars=['Mevcut Maliyet (₺)', 'Yeni Maliyet (₺)'], var_name='Durum', value_name='Maliyet')
            df_grafik = df_melted[df_melted['Maliyet'] > 0.01]
            chart_path = "temp_chart.png"
            if not df_grafik.empty:
                fig = px.bar(df_grafik, x='Durum', y='Maliyet', color='Grup', text_auto='.2s', title="Maliyetlerin Kaynağına Göre Dağılımı", color_discrete_map={'Kimyasal':'#0068c9', 'Sarf':'#83c9ff'})
                fig.update_layout(barmode='stack')
                fig.write_image(chart_path)
            else: chart_path = None
            
            report_data = { "customer_name": st.session_state.customer_name, "contact_person": st.session_state.contact_person, "sales_rep_name": st.session_state.sales_rep_name, "sales_rep_phone": st.session_state.sales_rep_phone, "date": datetime.date.today().strftime("%d-%m-%Y"), "total_market_str": locale.format_string('%.2f', df_dokum['Mevcut Maliyet (₺)'].sum(), grouping=True), "total_our_str": locale.format_string('%.2f', df_dokum['Yeni Maliyet (₺)'].sum(), grouping=True), "yearly_saving_str": locale.format_string('%.2f', yillik_tasarruf, grouping=True) }
            pdf_bytes = create_pdf_report(report_data, df_dokum, chart_path)
            
            if chart_path and os.path.exists(chart_path): os.remove(chart_path)

            st.download_button( label="Analiz Raporunu PDF Olarak İndir", data=pdf_bytes, file_name=f"{st.session_state.customer_name}_maliyet_analizi.pdf", mime="application/pdf")
            st.success("✅ PDF Raporu başarıyla oluşturuldu!")
        else:
            st.warning("PDF raporu oluşturmak için lütfen 1. Adım'a dönüp 'Müşteri Adı' girin.")

    with result_tabs[1]:
        st.header("Ürün Bazında Maliyet ve Tasarruf Dökümü (Aylık)")
        format_mapper = {'Mevcut Maliyet (₺)': '{:,.2f} ₺'.format, 'Yeni Maliyet (₺)': '{:,.2f} ₺'.format, 'Tasarruf (₺)': '{:,.2f} ₺'.format}
        st.dataframe(df_dokum.style.format(format_mapper), use_container_width=True)

    with result_tabs[2]:
        st.header("Aylık Harcamaların Dağılımı")
        df_melted = df_dokum.melt(id_vars=['Ürün Adı', 'Grup'], value_vars=['Mevcut Maliyet (₺)', 'Yeni Maliyet (₺)'], var_name='Durum', value_name='Maliyet')
        df_grafik = df_melted[df_melted['Maliyet'] > 0.01]
        if not df_grafik.empty:
            fig = px.bar(df_grafik, x='Durum', y='Maliyet', color='Grup', text_auto='.2s', title="Maliyetlerin Kaynağına Göre Dağılımı", color_discrete_map={'Kimyasal':'#0068c9', 'Sarf':'#83c9ff'})
            fig.update_layout(barmode='stack')
            st.plotly_chart(fig, use_container_width=True)
        else: st.info("Grafik oluşturmak için yeterli maliyet verisi bulunamadı.")
    
    st.markdown("---")
    if st.button("Yeni Analiz Yap / Ayarlara Dön"):
        st.session_state.step = "data_input"
        st.rerun()