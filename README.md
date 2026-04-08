# streamliting

[Streamlit](https://streamlit.io/)으로 만든 **채팅 UI** 예제입니다. 모델·API 없이 레이아웃(`st.chat_message`, `st.chat_input`)과 세션 상태만 사용합니다.

## 미리보기

![Streamlit chat UI](docs/images/chat-ui.png)

## 요구 사항

- Python **3.13** 이상

## 설치

[uv](https://docs.astral.sh/uv/)를 쓰는 경우:

```bash
uv sync
```

`pip`만 사용하는 경우:

```bash
pip install -e .
```

## 실행

```bash
uv run streamlit run main.py
```

또는 가상환경을 활성화한 뒤:

```bash
streamlit run main.py
```

브라우저에서 기본 주소는 `http://localhost:8501` 입니다.

## 프로젝트 구조

| 파일             | 설명                          |
| ---------------- | ----------------------------- |
| `main.py`        | Streamlit 앱 진입점 (채팅 UI) |
| `pyproject.toml` | 프로젝트 메타데이터 및 의존성 |

## 라이선스

프로젝트 루트에 라이선스 파일이 없다면 필요 시 추가하세요.
