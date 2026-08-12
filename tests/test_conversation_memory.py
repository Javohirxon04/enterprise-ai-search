import uuid

import pytest

from backend.app.services.conversation_memory import ConversationMemory


@pytest.fixture
def conversation_id():
    """Har bir test uchun alohida ID — real "data/conversations.db"
    ichidagi boshqa suhbatlarga tegmaslik uchun, oxirida tozalanadi."""
    generated_id = f"test-{uuid.uuid4().hex[:8]}"

    yield generated_id

    ConversationMemory().clear(generated_id)


def test_get_history_of_unknown_conversation_is_empty(conversation_id):
    memory = ConversationMemory()

    assert memory.get_history(conversation_id) == []


def test_add_message_persists_and_preserves_order(conversation_id):
    memory = ConversationMemory()

    memory.add_message(conversation_id, "user", "Surayyo kim?")
    memory.add_message(conversation_id, "assistant", "Surayyo Rahimov Android Developer.")

    history = memory.get_history(conversation_id)

    assert history == [
        {"role": "user", "content": "Surayyo kim?"},
        {"role": "assistant", "content": "Surayyo Rahimov Android Developer."},
    ]


def test_history_survives_a_new_service_instance(conversation_id):
    """SQLite'ga yozilganini tekshiradi: yangi ConversationMemory() obyekti
    (xuddi server qayta ishga tushgandagidek) eski tarixni ko'rishi kk."""
    ConversationMemory().add_message(conversation_id, "user", "Salom")

    new_memory_instance = ConversationMemory()

    assert new_memory_instance.get_history(conversation_id) == [
        {"role": "user", "content": "Salom"}
    ]


def test_clear_removes_only_that_conversation(conversation_id):
    memory = ConversationMemory()
    other_id = f"{conversation_id}-other"

    memory.add_message(conversation_id, "user", "Birinchi suhbat")
    memory.add_message(other_id, "user", "Ikkinchi suhbat")

    memory.clear(conversation_id)

    assert memory.get_history(conversation_id) == []
    assert memory.get_history(other_id) == [{"role": "user", "content": "Ikkinchi suhbat"}]

    memory.clear(other_id)
