import streamlit as st

st.set_page_config(page_title="音乐播放器", page_icon="🎵")

# -------------------------------------------------
# 1. 歌库（想加歌继续往里塞）
# -------------------------------------------------
SONGS = {
    "1": {
        "name": "最寂寞的时候",
        "artist": "卢广仲",
        "album": "七天",
        "url": "https://music.163.com/song/media/outer/url?id=109559.mp3",
        "pic": "https://p2.music.126.net/V96ubFWk7NMLVSrilwFI0w==/109951163618713138.jpg?param=130y130",
    },
    "2": {
        "name": "你",
        "artist": "郑润哲",
        "album": "你",
        "url": "https://music.163.com/song/media/outer/url?id=1406083061.mp3",
        "pic": "https://p2.music.126.net/OvnvQlFc8QSD7UnqtM9YYw==/109951164512103081.jpg?param=130y130",
    },
    "3": {
        "name": "红",
        "artist": "罗言",
        "album": "红",
        "url": "https://music.163.com/song/media/outer/url?id=1918576268.mp3",
        "pic": "https://p2.music.126.net/G-inyKjA-jO5MuOuV3g7Pg==/109951167027986653.jpg?param=130y130",
    },
}

# -------------------------------------------------
# 2. session 状态
# -------------------------------------------------
if "sid" not in st.session_state:
    st.session_state.sid = "1"  # 默认第一首

def switch_song():
    st.session_state.sid = st.session_state.pick

# -------------------------------------------------
# 3. 页面布局
# -------------------------------------------------
left, right = st.columns([1, 2])

with left:
    st.image(SONGS[st.session_state.sid]["pic"], width=240)

with right:
    st.markdown("### 正在播放")
    st.write(f"**歌曲：** {SONGS[st.session_state.sid]['name']}")
    st.write(f"**歌手：** {SONGS[st.session_state.sid]['artist']}")
    st.write(f"**专辑：** {SONGS[st.session_state.sid]['album']}")

    options = {k: f"{v['name']} - {v['artist']}" for k, v in SONGS.items()}
    st.selectbox(
        "切换歌曲",
        options.keys(),
        format_func=lambda x: options[x],
        key="pick",
        on_change=switch_song,
    )

    st.audio(SONGS[st.session_state.sid]["url"], format="audio/mp3")
