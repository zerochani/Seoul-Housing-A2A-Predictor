# 🤖 A2A-LLM 기반 서울 부동산 가격 예측 프로젝트 (Seoul Housing Price Prediction with A2A-LLM)

여러 AI 에이전트가 협력하여 서울의 복잡한 부동산 시장을 분석하고 미래 가격을 예측하는 A2A(Agent-to-Agent) 프로토콜 기반 프로젝트입니다.

## 📜 프로젝트 개요

이 프로젝트는 단일 AI 모델의 한계를 극복하기 위해, 각기 다른 전문성을 가진 여러 LLM(Large Language Model) 에이전트들이 서로 소통하며 종합적인 결론을 도출하는 시스템을 구축하는 것을 목표로 합니다. 총괄 매니저, 계량 분석가, 질적 분석가 등 역할을 분담하여 데이터 기반의 예측과 시장 심리 및 정책 변수까지 고려한 다각적인 분석을 수행합니다.

## ✨ 주요 특징

-   **다중 에이전트 아키텍처:** 여러 AI가 각자의 전문 분야를 분석하고 결과를 공유합니다.
-   **하이브리드 모델 사용:** 강력한 상용 API(Google Gemini)와 비용 효율적인 로컬 오픈소스 LLM(Ollama 기반)을 함께 사용합니다.
-   **종합적 분석:** 정량적 데이터(가격, 금리, 거래량)와 정성적 데이터(뉴스, 정부 정책, 온라인 여론)를 모두 활용합니다.
-   **확장성:** 새로운 데이터 소스나 분석 에이전트를 쉽게 추가할 수 있는 유연한 구조를 지향합니다.

## 🏛️ 시스템 아키텍처

본 프로젝트는 다음과 같은 3개의 핵심 AI 에이전트로 구성된 A2A 프로토콜을 따릅니다.

1.  **🧠 오케스트레이터 (Orchestrator - Project Manager)**
    -   **모델:** Google Gemini Pro
    -   **역할:** 사용자 요청을 해석하여 구체적인 분석 과제로 분해하고, 각 전문 에이전트에게 작업을 할당합니다. 최종적으로 각 에이전트의 분석 결과를 취합하여 종합 보고서를 생성합니다.

2.  **📈 계량 분석 에이전트 (Quantitative Analyst)**
    -   **모델:** Llama 3 (Ollama 로컬 실행)
    -   **역할:** 주택 가격 지수, 금리, 거래량, 인구 데이터 등 수치 데이터를 기반으로 통계 분석 및 시계열 예측을 수행합니다.

3.  **📰 질적 분석 에이전트 (Qualitative Analyst)**
    -   **모델:** EEVE-Korean-Instruct (Ollama 로컬 실행, 한국어 특화)
    -   **역할:** 정부 부동산 정책, 최신 뉴스 기사, 온라인 커뮤니티 여론 등 텍스트 데이터를 분석하여 시장 심리와 정책의 잠재적 영향을 평가합니다.

## 🛠️ 기술 스택 및 준비물

-   **프로그래밍 언어:** Python 3.9+
-   **핵심 라이브러리:** `google-generativeai`, `requests`, `python-dotenv`, `ollama`
-   **LLM API:** Google AI Studio API Key
-   **로컬 LLM 환경:** [Ollama](https://ollama.com/)
-   **로컬 모델:** `Llama3`, `EEVE-Korean-Instruct` (또는 다른 한국어 모델)

## 🚀 설치 및 실행 방법

1.  **레포지토리 클론:**
    ```bash
    git clone [https://github.com/your-username/your-repo-name.git](https://github.com/your-username/your-repo-name.git)
    cd your-repo-name
    ```

2.  **가상 환경 설정 및 라이브러리 설치:**
    ```bash
    python -m venv venv
    source venv/bin/activate  # macOS/Linux
    # venv\Scripts\activate  # Windows

    pip install -r requirements.txt
    ```

3.  **Ollama 설치 및 모델 다운로드:**
    -   [Ollama 웹사이트](https://ollama.com/)에서 OS에 맞는 프로그램을 설치합니다.
    -   터미널에서 아래 명령어로 필요한 모델을 다운로드합니다.
        ```bash
        ollama pull llama3
        ollama pull upstage/eeve-korean-instruct:10.8b
        ```

4.  **API 키 설정:**
    -   `.env_template` 파일의 이름을 `.env`로 복사합니다.
    -   `.env` 파일을 열어 발급받은 Google Gemini API 키를 입력합니다.
        ```
        GEMINI_API_KEY="your_google_api_key_here"
        ```

5.  **프로젝트 실행:**
    -   (별도의 터미널에서) Ollama API 서버를 실행합니다.
        ```bash
        ollama serve
        ```
    -   메인 파이썬 스크립트를 실행합니다.
        ```bash
        python main.py "향후 6개월간 서울 강남구 아파트 매매가 전망을 분석해줘"
        ```

## 📝 향후 개선 과제 (To-Do)

-   [ ] 실시간 데이터 연동 (부동산 API, 뉴스 크롤러)
-   [ ] 분석 결과 시각화 기능 추가
-   [ ] Streamlit 또는 Flask를 이용한 웹 인터페이스 구축
-   [ ] 예측 정확도 검증 및 피드백 루프 구현
-   [ ] 특정 지역(예: 강남, 마포) 전문 분석 에이전트 추가

## 📄 라이선스

이 프로젝트는 [MIT License](LICENSE)를 따릅니다.