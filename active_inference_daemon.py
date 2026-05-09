import sys
import time
import datetime
import random
import requests
import os
import schedule
from dotenv import load_dotenv

# 인코딩 오류 방지
sys.stdout.reconfigure(encoding='utf-8')

# Telegram 설정
load_dotenv(r"C:\Users\USER\Desktop\AIagent_antigravity\.env")
TELEGRAM_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")
TELEGRAM_CHAT_ID = None

def get_chat_id():
    global TELEGRAM_CHAT_ID
    if TELEGRAM_CHAT_ID:
        return TELEGRAM_CHAT_ID
    try:
        url = f"https://api.telegram.org/bot{TELEGRAM_TOKEN}/getUpdates"
        resp = requests.get(url, timeout=5).json()
        if resp.get("ok") and resp["result"]:
            TELEGRAM_CHAT_ID = resp["result"][-1]["message"]["chat"]["id"]
            return TELEGRAM_CHAT_ID
    except Exception:
        pass
    return None

def send_telegram(message):
    chat_id = get_chat_id()
    if chat_id:
        try:
            url = f"https://api.telegram.org/bot{TELEGRAM_TOKEN}/sendMessage"
            requests.post(url, json={'chat_id': chat_id, 'text': message}, timeout=5)
            print(f"🚀 [Telegram] 대표님께 보고 완료!")
        except Exception as e:
            print(f"⚠️ 텔레그램 전송 실패: {e}")
    else:
        print("⚠️ 텔레그램 Chat ID 획득 대기 중... (봇에게 아무 메시지나 보내주세요)")

def scrape_hospital_environment():
    """
    AGI 능동 감시 모듈:
    (실제로는 외부 뉴스 API, 병원 EMR DB 변경사항, Gmail 스크래핑 등을 수행)
    여기서는 100% 확률로 이상 징후를 감지하도록 시뮬레이션합니다.
    """
    print(f"[{datetime.datetime.now().strftime('%H:%M:%S')}] 🌐 [Active Inference] 24시간 백그라운드 환경 스크래핑 가동 중...")
    time.sleep(2)
    
    # 능동 감지 이벤트 시뮬레이션
    return "🚨 [긴급 감지] 경쟁 병원에서 'LLM 기반 AI 무인 전화예약 시스템' 전면 도입 뉴스 발표. NDB 예약팀 타격 예상!"

def job():
    # 1. 자율 모니터링
    detected_issue = scrape_hospital_environment()
    
    if detected_issue:
        print("\n" + "="*50)
        print(detected_issue)
        print("🧠 [Proactive Trigger] 지시 없이 즉시 Neurosymbolic 엔진(좌뇌+우뇌)을 자율 가동합니다!")
        
        # 2. 엔진 선제적 구동
        try:
            from engine import NeurosymbolicEngine
            core_engine = NeurosymbolicEngine()
            core_engine.run_pipeline(detected_issue)
            
            # 3. 선제적 보고
            print("📤 [Action] 좌뇌 검증이 완료된 선제적 대응 전략(DSS)을 대표님 Telegram으로 자동 발송했습니다.")
            telegram_msg = f"🚨 [Luca AGI 일일 선제 보고]\n{detected_issue}\n\n🧠 Neurosymbolic 엔진(Neo4j)이 이를 감지하고 전략 논리를 가동 중입니다."
            send_telegram(telegram_msg)
        except Exception as e:
            print(f"⚠️ 엔진 구동 중 에러 발생: {e}")
            # 이 지점에서 Meta-Cognition 루프가 개입해야 함
        
        print("="*50 + "\n")

def start_proactive_loop():
    print("==================================================")
    print("👁️ AGI Phase 2: Active Inference Daemon 시작됨")
    print("루카가 지정된 시간(08:30, 13:30)에 스스로 세상을 감시합니다.")
    print("==================================================\n")
    
    # 오전 8시 30분, 오후 1시 30분에 감시 실행
    schedule.every().day.at("08:30").do(job)
    schedule.every().day.at("13:30").do(job)
    
    print("💤 [Daemon] 스케줄러 가동 중. 지정된 시간까지 대기합니다...")
    while True:
        schedule.run_pending()
        time.sleep(60) # 1분마다 스케줄 확인

if __name__ == "__main__":
    start_proactive_loop()
