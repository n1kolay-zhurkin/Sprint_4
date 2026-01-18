import pytest
from main import BooksCollector


@pytest.fixture
def collector():
    """
    Фикстура для создания нового экземпляра BooksCollector
    перед каждым тестом.
    """
    return BooksCollector()


# ---------- add_new_book ----------

def test_add_new_book_adds_book(collector):
    """
    Проверка: книга с валидным названием
    добавляется в словарь books_genre.
    """
    collector.add_new_book('Гарри Поттер')

    assert 'Гарри Поттер' in collector.get_books_genre()


@pytest.mark.parametrize(
    'name',
    ['', 'A' * 41]
)
def test_add_new_book_invalid_name_not_added(collector, name):
    """
    Проверка: книга не добавляется,
    если название пустое или длиннее 40 символов.
    """
    collector.add_new_book(name)

    assert name not in collector.get_books_genre()


def test_add_new_book_duplicate_not_added(collector):
    """
    Проверка: одну и ту же книгу
    нельзя добавить в словарь дважды.
    """
    collector.add_new_book('Хоббит')
    collector.add_new_book('Хоббит')

    assert list(collector.get_books_genre().keys()).count('Хоббит') == 1


# ---------- set_book_genre / get_book_genre ----------

def test_set_book_genre_success(collector):
    """
    Проверка: жанр книги устанавливается,
    если книга существует и жанр допустим.
    """
    collector.add_new_book('Дюна')
    collector.set_book_genre('Дюна', 'Фантастика')

    assert collector.get_book_genre('Дюна') == 'Фантастика'


def test_set_book_genre_invalid_genre_not_set(collector):
    """
    Проверка: жанр не устанавливается,
    если он отсутствует в списке допустимых жанров.
    """
    collector.add_new_book('Дюна')
    collector.set_book_genre('Дюна', 'Роман')

    assert collector.get_book_genre('Дюна') == ''


# ---------- get_books_with_specific_genre ----------

def test_get_books_with_specific_genre_returns_correct_books(collector):
    """
    Проверка: метод возвращает только книги
    с указанным жанром.
    """
    collector.add_new_book('Оно')
    collector.add_new_book('Чужой')
    collector.set_book_genre('Оно', 'Ужасы')
    collector.set_book_genre('Чужой', 'Фантастика')

    result = collector.get_books_with_specific_genre('Ужасы')

    assert result == ['Оно']


# ---------- get_books_for_children ----------

def test_get_books_for_children_excludes_age_rating_genres(collector):
    """
    Проверка: книги с возрастным рейтингом
    не попадают в список книг для детей.
    """
    collector.add_new_book('Мадагаскар')
    collector.add_new_book('Шерлок')
    collector.set_book_genre('Мадагаскар', 'Мультфильмы')
    collector.set_book_genre('Шерлок', 'Детективы')

    result = collector.get_books_for_children()

    assert 'Мадагаскар' in result
    assert 'Шерлок' not in result


# ---------- favorites ----------

def test_add_book_in_favorites_success(collector):
    """
    Проверка: книга добавляется в избранное,
    если она есть в books_genre.
    """
    collector.add_new_book('Интерстеллар')
    collector.add_book_in_favorites('Интерстеллар')

    assert 'Интерстеллар' in collector.get_list_of_favorites_books()


def test_add_book_in_favorites_duplicate_not_added(collector):
    """
    Проверка: книгу нельзя добавить
    в избранное повторно.
    """
    collector.add_new_book('Интерстеллар')
    collector.add_book_in_favorites('Интерстеллар')
    collector.add_book_in_favorites('Интерстеллар')

    assert collector.get_list_of_favorites_books().count('Интерстеллар') == 1


def test_delete_book_from_favorites_removes_book(collector):
    """
    Проверка: книга удаляется из избранного,
    если она там присутствует.
    """
    collector.add_new_book('Матрица')
    collector.add_book_in_favorites('Матрица')
    collector.delete_book_from_favorites('Матрица')

    assert 'Матрица' not in collector.get_list_of_favorites_books()