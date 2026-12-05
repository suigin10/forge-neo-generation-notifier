import gradio as gr
from modules import script_callbacks


def create_tab():
    with gr.Blocks(analytics_enabled=False) as interface:
        gr.HTML('<p id="generation-notifier-permission" role="status"></p>')
        with gr.Row():
            gr.Button(
                "Enable notifications",
                variant="primary",
                elem_id="generation-notifier-permission-button",
            )
            gr.Button("Notification sound", elem_id="generation-notifier-sound-button")
        gr.HTML('<p id="generation-notifier-elapsed">Idle</p>')

    return [(interface, "Generation Notifier", "generation_notifier")]


script_callbacks.on_ui_tabs(create_tab)
