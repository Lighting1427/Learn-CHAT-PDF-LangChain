css = '''
<style>
/* สร้าง Animation ให้ข้อความเด้งขึ้นมา */
@keyframes slideIn {
  from {
    opacity: 0;
    transform: translateY(10px);
  }
  to {
    opacity: 1;
    transform: translateY(0);
  }
}

.chat-row {
    display: flex;
    margin-bottom: 1.5rem;
    align-items: flex-end; 
    animation: slideIn 0.3s ease-out;
    width: 100%;
}

.row-reverse {
    flex-direction: row-reverse;
}

/* กล่องข้อความ */
.chat-bubble {
    padding: 12px 18px;
    border-radius: 15px;
    max-width: 75%;
    font-family: "Source Sans Pro", sans-serif, "Segoe UI", Roboto;
    font-size: 16px;
    line-height: 1.5;
    position: relative;
    box-shadow: 0 2px 5px rgba(0,0,0,0.1);
}

/* สีของ Bot */
.bot-bubble {
    background-color: #f0f2f6; /* สีเทาอ่อน */
    color: #31333F;
    border-bottom-left-radius: 2px; /* ทำมุมแหลมฝั่งซ้าย */
    margin-left: 10px;
}

/* สีของ User */
.user-bubble {
    background: linear-gradient(135deg, #007bff 0%, #0056b3 100%); /* สีฟ้าไล่เฉด */
    color: white;
    border-bottom-right-radius: 2px; /* ทำมุมแหลมฝั่งขวา */
    margin-right: 10px;
}

/* รูป Avatar */
.avatar-icon {
    width: 40px;
    height: 40px;
    border-radius: 50%;
    object-fit: cover;
    border: 2px solid #ececec;
    background-color: #fff;
    display: flex;
    justify-content: center;
    align-items: center;
    font-size: 20px;
    flex-shrink: 0; /* ป้องกันรูปบี้ */
}

@media (prefers-color-scheme: dark) {
    .bot-bubble {
        background-color: #262730;
        color: #e0e0e0;
        border: 1px solid #4a4a4a;
    }
}
</style>
'''

bot_template = '''
<div class="chat-row">
    <div class="avatar-icon">
        <img src="https://cdn-icons-png.flaticon.com/512/4712/4712027.png" style="width: 100%; height: 100%; border-radius: 50%;">
    </div>
    <div class="chat-bubble bot-bubble">
        {{MSG}}
    </div>
</div>
'''

user_template = '''
<div class="chat-row row-reverse">
    <div class="avatar-icon">
        <img src="https://cdn-icons-png.flaticon.com/512/9131/9131529.png" style="width: 100%; height: 100%; border-radius: 50%;">
    </div>    
    <div class="chat-bubble user-bubble">
        {{MSG}}
    </div>
</div>
'''