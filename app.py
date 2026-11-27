
import streamlit as st
import asyncio
import sys
from pathlib import Path

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client


# 1. Project paths
PROJECT_DIR = Path(__file__).resolve().parent

MCP_SERVER = (
    PROJECT_DIR
    / "YouTube Content Creation Agent"
    / "YouTube Content Creation StoryForge Agent"
    / "mcp_server.py"
)


# 2. MCP Client function
async def call_mcp_tool(tool_name, query):

    server_params = StdioServerParameters(
        command=sys.executable,
        args=[str(MCP_SERVER)],
        cwd=str(PROJECT_DIR)
    )

    async with stdio_client(server_params) as (read, write):

        async with ClientSession(read, write) as session:

            await session.initialize()

            result = await session.call_tool(
                tool_name,
                arguments={"query": query}
            )

            if result.isError:
                raise RuntimeError("MCP tool returned an error.")

            return "\n\n".join(
                item.text
                for item in result.content
                if hasattr(item, "text")
            )


def run_mcp_tool(tool_name, query):
    return asyncio.run(call_mcp_tool(tool_name, query))


# 3. Streamlit page setup
st.set_page_config(
    page_title="StoryForge Agent",
    page_icon="🌐",
    layout="centered",
    initial_sidebar_state="collapsed"
)


# 4. Custom CSS
st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #071426, #102c50);
    color: white;
}

h1, h2, h3, p, label {
    color: white !important;
}

.stButton button {
    background-color: #2471c8;
    color: white;
    border-radius: 10px;
    border: none;
    padding: 10px 20px;
}

.stTextInput input {
    border-radius: 8px;
}
</style>
""", unsafe_allow_html=True)


# 5. App heading
st.title("🌐 StoryForge Agent")
st.write("Your AI-powered YouTube content creation assistant.")

st.divider()


# 6. Check MCP server file
if not MCP_SERVER.exists():
    st.error(f"MCP server file not found: {MCP_SERVER}")
    st.stop()


# 7. Topic input
st.subheader("🔎 Research Your Topic")

with st.form("topic_form"):

    topic = st.text_input(
        "Enter your video topic",
        placeholder="Example: What is Agentic AI?"
    )

    submit = st.form_submit_button("Get Latest Information")


# 8. Search using MCP Tool 1
if submit:

    if not topic.strip():
        st.warning("Please enter a topic.")

    else:

        with st.spinner("Searching the latest information..."):

            try:
                information = run_mcp_tool(
                    "get_latest_info_mcp",
                    topic
                )

                st.session_state["topic"] = topic
                st.session_state["information"] = information

            except Exception as error:
                st.error(f"MCP Error: {error}")


# 9. Display research results
if "information" in st.session_state:

    st.subheader("📚 Latest Research Results")

    st.write(st.session_state["information"])

    st.divider()

    # 10. Ask whether user wants a script
    choice = st.radio(
        "Do you want to generate a video script?",
        ["Yes", "No"],
        horizontal=True
    )

    # 11. Generate script using MCP Tool 2
    if choice == "Yes":

        if st.button("🎬 Generate Video Script"):

            with st.spinner("Generating your video script..."):

                try:
                    script = run_mcp_tool(
                        "get_video_script_mcp",
                        st.session_state["topic"]
                    )

                    st.session_state["video_script"] = script

                except Exception as error:
                    st.error(f"MCP Error: {error}")

    elif choice == "No":
        st.info("You can generate a video script whenever you need one.")


# 12. Display and download script
if "video_script" in st.session_state:

    st.subheader("🎥 Your Video Script")

    st.write(st.session_state["video_script"])

    st.download_button(
        label="⬇️ Download Video Script",
        data=st.session_state["video_script"],
        file_name="video_script.txt",
        mime="text/plain"
    )
