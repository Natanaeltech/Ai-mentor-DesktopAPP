import pytest
from domain.entities import Conversation, Message, Role, Settings

def __aiter_chunks(chunks):
    async def gen():
        for c in chunks:
            yield c
    return gen()

@pytest.mark.asyncio
async def test_send_message_stream(chat_service, mock_conv_repo, mock_llm_client, mock_settings_repo):
    conv = Conversation(id=1, user_id=1, title="Test")
    chat_service.current_conv = conv
    mock_settings_repo.get_for_user.return_value = Settings(model="qwen3")
    mock_llm_client.generate_stream.return_value = __aiter_chunks(["Bonjour", " monde"])

    mock_conv_repo.add_message.side_effect = lambda msg: setattr(msg, 'id', 1) or msg

    chunks = []
    async for chunk in chat_service.send_message("Hello"):
        chunks.append(chunk)
    assert "".join(chunks) == "Bonjour monde"
    assert len(conv.messages) == 2
    assert conv.messages[0].role == Role.USER
    assert conv.messages[1].role == Role.ASSISTANT
    mock_conv_repo.update.assert_called()

@pytest.mark.asyncio
async def test_regenerate_last(chat_service, mock_conv_repo, mock_llm_client, mock_settings_repo):
    conv = Conversation(id=1, user_id=1)
    conv.messages = [
        Message(id=1, conversation_id=1, role=Role.USER, content="Question?"),
        Message(id=2, conversation_id=1, role=Role.ASSISTANT, content="Ancienne réponse")
    ]
    chat_service.current_conv = conv
    mock_settings_repo.get_for_user.return_value = Settings(model="qwen3")
    mock_llm_client.generate_stream.return_value = __aiter_chunks(["Nouvelle réponse"])

    chunks = []
    async for chunk in chat_service.regenerate_last():
        chunks.append(chunk)
    assert "".join(chunks) == "Nouvelle réponse"
    user_msgs = [m for m in conv.messages if m.role == Role.USER]
    assert len(user_msgs) == 1
