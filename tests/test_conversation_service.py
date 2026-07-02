from domain.entities import Conversation

def test_get_user_conversations(conv_service, mock_conv_repo):
    mock_conv_repo.get_all_for_user.return_value = [
        Conversation(id=1, title="Conv1"),
        Conversation(id=2, title="Conv2")
    ]
    convs = conv_service.get_user_conversations(1)
    assert len(convs) == 2

def test_rename(conv_service, mock_conv_repo):
    conv = Conversation(id=1, title="Old")
    mock_conv_repo.get_by_id.return_value = conv
    conv_service.rename(1, "New")
    assert conv.title == "New"
    mock_conv_repo.update.assert_called_once()

def test_toggle_favorite(conv_service, mock_conv_repo):
    conv = Conversation(id=1, favorite=False)
    mock_conv_repo.get_by_id.return_value = conv
    conv_service.toggle_favorite(1)
    assert conv.favorite is True
