"""Streamlit: generic chat UI shell (no model/API)."""

import streamlit as st


def main() -> None:
    # 샘플 메시지
    demo_messages = [
        {
            "role": "assistant",
            "content": "안녕하세요. 이 화면은 **UI만** 있는 채팅 레이아웃 예시입니다.",
        },
        {"role": "user", "content": "사용자 말풍선은 오른쪽에 표시됩니다."},
        {"role": "assistant", "content": "어시스턴트 말풍선은 왼쪽에 표시됩니다."},
    ]

    # 메시지 상태 초기화
    if "messages" not in st.session_state:
        st.session_state.messages = list(demo_messages)

    # 메시지 표시
    for msg in st.session_state.messages:
        with st.chat_message(msg["role"]):
            st.markdown(msg["content"])

    # 메시지 입력
    if prompt := st.chat_input("메시지를 입력하세요..."):
        st.session_state.messages.append({"role": "user", "content": prompt})
        st.rerun()


if __name__ == "__main__":
    main()
