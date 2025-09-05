# 🤖 A2A-LLM 기반 서울 부동산 가격 예측 프로젝트 (Seoul Housing Price Prediction with A2A-LLM)

여러 AI 에이전트가 협력하여 서울의 복잡한 부동산 시장을 분석하고 미래 가격을 예측하는 A2A(Agent-to-Agent) 프로토콜 기반 프로젝트입니다.

### 💡 주요 변경사항 (Important Changes)
프로젝트 초기 설계 이후, 실제 API 및 모델 환경 변화에 따라 아래와 같이 핵심 모델이 업데이트되었습니다. 이 문서는 최종적으로 성공한 버전을 기준으로 작성되었습니다.
- **오케스트레이터:** `gemini-pro` 모델이 최신 API에서 지원되지 않아, 더 빠르고 효율적인 **`gemini-1.5-flash-latest`** 모델로 변경되었습니다.
- **질적 분석 에이전트:** Ollama 라이브러리에서 특정 한국어 모델(`EEVE`)의 `pull`이 불안정하여, Hugging Face에서 모델 원본 파일(`.gguf`)을 직접 다운로드한 후 `ollama create` 명령어로 **수동 생성한 커스텀 모델(`my-korean-model`)**을 사용합니다.

## 📜 프로젝트 개요

이 프로젝트는 단일 AI 모델의 한계를 극복하기 위해, 각기 다른 전문성을 가진 여러 LLM(Large Language Model) 에이전트들이 서로 소통하며 종합적인 결론을 도출하는 시스템을 구축하는 것을 목표로 합니다. 총괄 매니저, 계량 분석가, 질적 분석가 등 역할을 분담하여 데이터 기반의 예측과 시장 심리 및 정책 변수까지 고려한 다각적인 분석을 수행합니다.

## 🏛️ 시스템 아키텍처

본 프로젝트는 다음과 같은 3개의 핵심 AI 에이전트로 구성된 A2A 프로토콜을 따릅니다.

1.  **🧠 오케스트레이터 (Orchestrator - Project Manager)**
    -   **모델:** **Google Gemini 1.5 Flash (`gemini-1.5-flash-latest`)**
    -   **역할:** 사용자 요청을 해석하여 구체적인 분석 과제로 분해하고, 각 전문 에이전트에게 작업을 할당합니다. 최종적으로 각 에이전트의 분석 결과를 취합하여 종합 보고서를 생성합니다.

2.  **📈 계량 분석 에이전트 (Quantitative Analyst)**
    -   **모델:** Llama 3 (Ollama 로컬 실행)
    -   **역할:** 주택 가격 지수, 금리, 거래량, 인구 데이터 등 수치 데이터를 기반으로 통계 분석 및 시계열 예측을 수행합니다.

3.  **📰 질적 분석 에이전트 (Qualitative Analyst)**
    -   **모델:** **Custom Korean LLM (`my-korean-model`, EEVE 기반)**
    -   **역할:** 정부 부동산 정책, 최신 뉴스 기사, 온라인 커뮤-니티 여론 등 텍스트 데이터를 분석하여 시장 심리와 정책의 잠재적 영향을 평가합니다.

## 🛠️ 기술 스택 및 준비물

-   **프로그래밍 언어:** Python 3.9+
-   **핵심 라이브러리:** `google-generativeai`, `python-dotenv`, `ollama`
-   **LLM API:** Google AI Studio API Key (Vertex AI API 활성화 필요)
-   **로컬 LLM 환경:** [Ollama](https://ollama.com/) (최신 버전 권장)
-   **로컬 모델:**
    -   `Llama3`
    -   `my-korean-model` (EEVE GGUF 파일을 이용해 직접 생성)
-   **Modelfile:** 커스텀 Ollama 모델 생성을 위한 레시피 파일

## 🚀 설치 및 실행 방법

1.  **레포지토리 클론 및 이동:**
    ```bash
    git clone [https://github.com/your-username/Seoul-Housing-A2A-Predictor.git](https://github.com/your-username/Seoul-Housing-A2A-Predictor.git)
    cd Seoul-Housing-A2A-Predictor
    ```

2.  **가상 환경 설정 및 라이브러리 설치:**
    ```bash
    python -m venv venv
    source venv/bin/activate  # macOS/Linux
    # venv\Scripts\activate  # Windows
    
    pip install -r requirements.txt
    ```

3.  **Ollama 로컬 모델 설정:**

    **A. Llama 3 모델 다운로드:**
    ```bash
    ollama pull llama3
    ```

    **B. 커스텀 한국어 모델 생성:**
    -   **파일 다운로드:** 웹 브라우저에서 [heegyu/EEVE-Korean-Instruct-10.8B-v1.0-GGUF](https://huggingface.co/heegyu/EEVE-Korean-Instruct-10.8B-v1.0-GGUF/blob/main/ggml-model-Q4_K_M.gguf) 페이지에 접속하여 `ggml-model-Q4_K_M.gguf` 파일을 다운로드하고, 이 프로젝트 폴더 안으로 옮깁니다.

    -   **`Modelfile` 생성:** 프로젝트 폴더 안에 `Modelfile`이라는 이름의 파일을 만들고 아래 내용을 정확히 한 줄만 입력합니다.
        ```
        FROM ./ggml-model-Q4_K_M.gguf
        ```

    -   **Ollama 모델 생성:** 터미널에서 아래 명령어를 실행하여 `my-korean-model`이라는 이름으로 모델을 생성합니다.
        ```bash
        ollama create my-korean-model -f Modelfile
        ```

4.  **API 키 설정:**
    -   `.env` 파일을 프로젝트 폴더에 생성합니다.
    -   파일을 열어 발급받은 Google Gemini API 키를 입력합니다.
        ```
        GEMINI_API_KEY="your_google_api_key_here"
        ```

5.  **프로젝트 실행:**
    -   새로운 터미널 창을 열고 Ollama 서버를 실행합니다.
        ```bash
        ollama serve
        ```
    -   원래의 터미널로 돌아와 메인 파이썬 스크립트를 실행합니다.
        ```bash
        python main.py "향후 6개월간 서울 강남구 아파트 매매가 전망을 분석해줘"
        ```

## 📝 향후 개선 과제 (To-Do)

-   [ ] 실시간 데이터 연동 (부동산 API, 뉴스 크롤러)
-   [ ] 분석 결과 시각화 기능 추가
-   [ ] Streamlit 또는 Flask를 이용한 웹 인터페이스 구축
-   [ ] 예측 정확도 검증 및 피드백 루프 구현

## 📄 라이선스

이 프로젝트는 [MIT License](LICENSE)를 따릅니다.