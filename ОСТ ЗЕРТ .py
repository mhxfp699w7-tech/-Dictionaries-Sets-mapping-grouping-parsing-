# 11. Ең үлкен мәні бар кілт
def highest_score(scores):
    return max(scores, key=scores.get)


# 12. Ұзындықты сәйкестендіру
def words_length_dict(words):
    return {word: len(word) for word in words}


# 13. Бастапқы әрпі бойынша топтастыру
def group_by_first_letter(names):
    result = {}
    for name in names:
        first_letter = name[0]
        result.setdefault(first_letter, []).append(name)
    return result


# 14. Жұп және тақ сандарды топтастыру
def group_even_odd():
    numbers = range(1, 21)
    return {
        "even": [n for n in numbers if n % 2 == 0],
        "odd": [n for n in numbers if n % 2 != 0]
    }


# 15. Мәні бойынша топтастыру
def group_by_category(items):
    result = {}
    for item, category in items.items():
        result.setdefault(category, []).append(item)
    return result
