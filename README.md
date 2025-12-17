# Chat with PDF (Local RAG)

![Python](https://img.shields.io/badge/Python-3.10%2B-blue?style=for-the-badge&logo=python&logoColor=white)
![LangChain](https://img.shields.io/badge/LangChain-Integration-green?style=for-the-badge&logo=langchain&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-UI-red?style=for-the-badge&logo=streamlit&logoColor=white)
![Ollama](https://img.shields.io/badge/Ollama-Local%20LLM-black?style=for-the-badge&logo=ollama&logoColor=white)

**Chat with PDF** คือ AI Chatbot ที่สามารถรับ PDF และ ตอบคำถามในรูปแบบภาษาไทยได้ และสามารถใช้งานได้บนเครื่องตัวเอง (Local Run)

## ⚙️ สิ่งที่ใช้ในการสร้าง

| Component        | Technology                | Description                                |
| :--------------- | :------------------------ | :----------------------------------------- |
| **LLM**          | `Qwen 2.5 (7B)`           | รันผ่าน Ollama                             |
| **Embedding**    | `paraphrase-multilingual` | แปลงข้อความเป็นตัวเลข (รองรับภาษาไทยได้ดี) |
| **Vector Store** | `FAISS`                   | ระบบค้นหาความเหมือนของข้อมูล               |
| **Framework**    | `LangChain` + `Streamlit` | เชื่อมต่อระบบและแสดงผล UI                  |

---

## 📋 สิ่งที่ต้องเตรียม (Prerequisites)

1.  **Python 3.10+**
2.  **Ollama**: โปรแกรมสำหรับรัน AI Model [👉 โหลดได้ที่ ollama.com](https://ollama.com)
3.  **RAM**: แนะนำขั้นต่ำ **8GB** (สำหรับโมเดล 7B) หรือ **16GB**

---

## 🛠️ ขั้นตอนการติดตั้ง (Installation)

### 1. ติดตั้งและเตรียม Model (Ollama)

เปิด Terminal (CMD หรือ PowerShell) แล้วพิมพ์คำสั่ง:

```bash
ollama pull qwen2.5:7b
```

### 2. เตรียม Python Environment

```bash
# สร้าง Virtual Environment
python -m venv venv

# เปิดใช้งาน (Activate)
# สำหรับ Windows:
.\venv\Scripts\activate

# สำหรับ Mac/Linux:
source venv/bin/activate
```

### 3. ติดตั้ง Library ที่จำเป็น

สร้างไฟล์ `requirements.txt` และรันคำสั่ง:

```bash
pip install -r requirements.txt
```

<details>
<summary>คลิกเพื่อดูรายการใน requirements.txt</summary>

```text
streamlit
langchain
langchain-community
langchain-core
langchain-text-splitters
pypdf2
python-dotenv
faiss-cpu
sentence-transformers
```

</details>

---

## 🚀 วิธีการใช้งาน (Usage)

1.  **ตรวจสอบ Ollama**: ดูที่ Icon มุมขวาล่างของ Taskbar ว่า Ollama ทำงานอยู่
2.  **รันโปรแกรม**:
    ```bash
    streamlit run app.py
    ```
3.  **ใช้งานผ่าน Web Browser**:
    - **Step 1 Chat**: พิมพ์คำถามภาษาไทยในช่องแชทได้เลย!
    - **Step 2 Upload**: ที่แถบด้านซ้าย (Sidebar) ลากไฟล์ PDF ลงไป (ตัวอย่าง เอกสารใช้ทดสอบ.pdf)
    - **Step 3 Process**: กดปุ่ม **"Process"** รอจนขึ้น "พร้อมใช้งานแล้ว!"

---

## 💡 คำแนะนำ (Tips)

- **Performance**: ความเร็วขึ้นอยู่กับ CPU/GPU ของคุณ
- **Accuracy**: หาก AI ตอบไม่ตรง ให้ลองถามเจาะจงมากขึ้น หรือตรวจสอบว่า PDF เป็น Text-based ไม่ใช่รูปภาพสแกน
- **Model Size**: หากเครื่องช้า สามารถเปลี่ยนไปใช้รุ่นเล็กเช่น `qwen2.5:3b` หรือ `llama3.2:3b` (ต้อง `ollama pull` รุ่นนั้นๆ ก่อนและแก้โค้ดใน `app.py`)

---

## 🙏 Credits

โปรเจกต์นี้เรียนรู้และประยุกต์มาจาก:

- **YouTube Channel**: [Alejandro AO - Software & Ai](https://www.youtube.com/watch?v=dXxQ0LR-3Hg)
- **Community**: Open Source Libraries (LangChain, Streamlit, HuggingFace)
