def test_get_stats(stats_service, mock_conv_repo, mock_prog_repo, mock_quiz_repo):
    mock_conv_repo.get_all_for_user.return_value = [1, 2, 3]  # 3 conversations
    mock_prog_repo.get_for_user.return_value = []
    mock_quiz_repo.get_results_for_user.return_value = []

    stats = stats_service.get_stats(1)
    assert stats["nb_conversations"] == 3
    assert stats["score_moyen"] == 0
    assert stats["modules_termines"] == 0
