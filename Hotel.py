import streamlit as st
from datetime import date, timedelta

# การตั้งค่าเว็บไซต์
st.set_page_config(
    page_title="HOTEL ROOM BOOKING",
    page_icon="🏨",
    layout="wide"
)

# กำหนดราคาห้องพัก
prices = {
    "Standard": 800,
    "Superior": 1200,
    "Deluxe": 1800
}

# แสดงหัวข้อเว็บไซต์
st.title("🏨 HOTEL ROOM BOOKING")
st.write("ระบบจองห้องพักออนไลน์")

st.divider()

# แสดงประเภทห้องพัก
st.subheader("ประเภทห้องพัก")

col1, col2, col3 = st.columns(3)

with col1:
    st.info("STANDARD")
    st.write("ห้องพักมาตรฐาน")
    st.write("800 บาท / คืน")

with col2:
    st.info("SUPERIOR")
    st.write("ห้องพักขนาดใหญ่ พร้อมสิ่งอำนวยความสะดวกเพิ่มเติม")
    st.write("1,200 บาท / คืน")

with col3:
    st.info("DELUXE")
    st.write("ห้องพักระดับพรีเมียม")
    st.write("1,800 บาท / คืน")

st.divider()

# แบบฟอร์มจองห้องพัก
st.subheader("แบบฟอร์มจองห้องพัก")

name = st.text_input("ชื่อผู้จอง")
phone = st.text_input("เบอร์โทรศัพท์")

room = st.selectbox(
    "เลือกประเภทห้องพัก",
    ["Standard", "Superior", "Deluxe"]
)

quantity = st.number_input(
    "จำนวนห้องพัก",
    min_value=1,
    max_value=10,
    value=1,
    step=1
)

# เลือกวันเข้าพักและวันออก
check_in = st.date_input(
    "วันที่เข้าพัก",
    value=date.today()
)

check_out = st.date_input(
    "วันที่ออกจากที่พัก",
    value=date.today() + timedelta(days=1),
    min_value=date.today()
)

st.divider()

# คำนวณราคาห้องพัก
price = prices[room]
nights = (check_out - check_in).days

if nights > 0:
    total = price * quantity * nights

    st.subheader("รายละเอียดราคา")
    st.write("ราคาต่อห้อง:", f"{price:,} บาท / คืน")
    st.write("จำนวนห้อง:", quantity, "ห้อง")
    st.write("จำนวนคืน:", nights, "คืน")
    st.subheader(f"ราคารวม {total:,} บาท")
else:
    total = 0
    st.error("วันที่ออกจากที่พักต้องอยู่หลังวันที่เข้าพัก")

st.divider()

# ยืนยันการจอง
if st.button("ยืนยันการจองห้องพัก"):

    if name.strip() == "":
        st.error("กรุณากรอกชื่อผู้จอง")

    elif phone.strip() == "":
        st.error("กรุณากรอกเบอร์โทรศัพท์")

    elif len(phone.strip()) < 9:
        st.error("กรุณาตรวจสอบเบอร์โทรศัพท์")

    elif nights <= 0:
        st.error("กรุณาเลือกวันที่เข้าพักและวันออกให้ถูกต้อง")

    else:
        st.success("จองห้องพักเรียบร้อยแล้ว!")

        st.subheader("สรุปรายการจอง")

        st.write("ชื่อผู้จอง:", name)
        st.write("เบอร์โทรศัพท์:", phone)
        st.write("ประเภทห้องพัก:", room)
        st.write("วันที่เข้าพัก:", check_in.strftime("%d/%m/%Y"))
        st.write("วันที่ออก:", check_out.strftime("%d/%m/%Y"))
        st.write("จำนวนห้อง:", quantity, "ห้อง")
        st.write("จำนวนคืน:", nights, "คืน")
        st.write("ราคาต่อห้อง:", f"{price:,} บาท")

        st.success(f"ราคารวมทั้งหมด {total:,} บาท")

        st.info("หมายเหตุ: รายการนี้เป็นการจองห้องพัก ยังไม่มีการชำระเงิน")

# ข้อความท้ายเว็บไซต์
st.divider()
st.caption("HOTEL ROOM BOOKING | ระบบจองห้องพักออนไลน์")
