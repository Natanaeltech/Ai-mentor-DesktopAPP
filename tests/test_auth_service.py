import pytest
import bcrypt
from domain.entities import User

def test_register_success(auth_service, mock_user_repo, mock_settings_repo):
    mock_user_repo.get_by_email.return_value = None
    mock_user_repo.add.side_effect = lambda u: setattr(u, 'id', 1) or u

    user = auth_service.register("testuser", "test@example.com", "password123")
    assert user.username == "testuser"
    assert mock_user_repo.add.called
    mock_settings_repo.save.assert_called_once()

def test_register_existing_email(auth_service, mock_user_repo):
    mock_user_repo.get_by_email.return_value = User(id=1, email="test@example.com")
    with pytest.raises(ValueError, match="déjà utilisé"):
        auth_service.register("testuser", "test@example.com", "password123")

def test_login_success(auth_service, mock_user_repo, mock_history_repo):
    hashed = bcrypt.hashpw("password123".encode(), bcrypt.gensalt()).decode()
    user = User(id=1, email="test@example.com", password_hash=hashed)
    mock_user_repo.get_by_email.return_value = user

    result = auth_service.login("test@example.com", "password123")
    assert result.id == 1
    mock_history_repo.add.assert_called_once()

def test_login_wrong_password(auth_service, mock_user_repo, mock_history_repo):
    hashed = bcrypt.hashpw("password123".encode(), bcrypt.gensalt()).decode()
    user = User(id=1, email="test@example.com", password_hash=hashed)
    mock_user_repo.get_by_email.return_value = user

    with pytest.raises(ValueError, match="incorrect"):
        auth_service.login("test@example.com", "wrongpass")

def test_change_password(auth_service, mock_user_repo):
    old_hash = bcrypt.hashpw("oldpass".encode(), bcrypt.gensalt()).decode()
    user = User(id=1, password_hash=old_hash)
    mock_user_repo.get_by_id.return_value = user

    auth_service.change_password(1, "oldpass", "newpass")
    assert bcrypt.checkpw("newpass".encode(), user.password_hash.encode())
    mock_user_repo.update.assert_called_once()

def test_change_password_wrong_old(auth_service, mock_user_repo):
    old_hash = bcrypt.hashpw("oldpass".encode(), bcrypt.gensalt()).decode()
    user = User(id=1, password_hash=old_hash)
    mock_user_repo.get_by_id.return_value = user

    with pytest.raises(ValueError, match="incorrect"):
        auth_service.change_password(1, "wrongold", "newpass")
