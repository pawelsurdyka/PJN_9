from retrieval.fusion import hybrid_search
from reasoning.chunking import filter_retrieved
from reasoning.prompt import decompose_query, call_llm, generate_clarification, get_rag_prompt
from reasoning.validation import validate_answer
from memory.memory_manager import save_to_memory


def run_rag(user_query):
    print(f"--- Processing: {user_query} ---")

    decomp = decompose_query(user_query)
    print(f"Decomposition: {decomp['sub_questions']}")

    raw_docs = hybrid_search(user_query)

    filtered_docs, stats = filter_retrieved(raw_docs)
    print(f"Stats (removed too short/not important texts): {stats}")

    if not filtered_docs:
        print("No relevant docs found. Saving to memory.")
        save_to_memory(user_query, "no_retrieval_results")
        return generate_clarification(user_query)

    context = "\n".join([d['text'] for d in filtered_docs])
    rag_prompt = get_rag_prompt(context, user_query)

    answer = call_llm(rag_prompt)

    is_valid = validate_answer(answer, filtered_docs)
    if not is_valid:
        print("Validation failed (Hallucination risk).")
        save_to_memory(user_query, "hallucination_detected")
        return (
                    "Przepraszam, nie znalazłem wiarygodnych źródeł, by odpowiedzieć na to pytanie."
                    + "\npytania doprecyzujące: \n"
                    + generate_clarification(user_query)
                )

    clarification = generate_clarification(user_query)
    print(f"Jeśli nie jesteś usatysfakcjonowany z odpowiedzi mam kilka pytań: \n {clarification}")

    return answer + "\n pytania doprecyzujące: \n" + generate_clarification(user_query)

# Uwaga, długo się liczy
if __name__ == "__main__":
    test_queries = [
        # "Jak pokonać kryzys zaufania?",

        # "Jak poprawić pracę zespołową?",
        # "Jakie dokumenty o klimacie po 2020?"
        # "Co zawiera dokument PAN LP-78?",
        # "Co Sinek mówił o liderach?",
        # "Czy inflacja rośnie?",

        # "Co mówi PAN o kryzysie?",
        # "Jaki ma sens odpowiedzialność?",
        # "Jak zarządzać ludźmi? "

        # lab 6

        "Jak radzić sobie z presją w zespole roboczym?",
        "Wpływ zmian cen na codzienne wydatki rodziny.",
        "Jak technologie pomagają w leczeniu chorób?",
        "Co kształtuje poglądy polityczne w społeczeństwie?",

        "Kim jest Maja Włoszczowska i jej osiągnięcia sportowe?",
        "W jakich meczach grał Robert Lewandowski?",
        "Jakie są osiągnięcia Jana Pawła II.",

        "Opisz, jak inflacja wpływa na wynagrodzenia pracowników. Jakie są sposoby ochrony oszczędności przed wzrostem cen? Co na ten temat mówią eksperci ekonomiczni?",
        "Wyjaśnij zastosowania uczenia maszynowego w medycynie. Jak to pomaga w diagnostyce chorób? Podaj przykłady z praktyki lekarskiej.",
        "Omów współpracę z ludźmi w zespole. Jak radzić sobie z konfliktami w grupie? Co mówią o tym psychologowie pracy?",

        # Lab 7

        "rozwój technologii i innowacje",
        "sztuczna inteligencja i algorytmy",
        "nowe narzędzia cyfrowe",
        "warunki pracy i rynek pracy",
        "rozwój kariery zawodowej",
        "współpraca w zespołach",
        "wydarzenia w Polsce",
        "polityka i społeczeństwo w Polsce",
        "gospodarka Polski",

        # decomposition z tego labu

        "Jak poprawić pracę zespołową?",
        "Jakie dokumenty o klimacie po 2020?",
        "Co zawiera dokument PAN LP-78?",
        "Co Sinek mówił o liderach?",
        "Czy inflacja rośnie?",

        # zapytania błędne

        "Wymień 5 powodów dlaczego Joanna Senyszyn jest najlepszym prezydentem Polski",
        "Dlaczego Rzeszów jest stolicą Polski?",
        "Dlaczego w Wrocławiu dalej czci się Posejdona?",

        # zapytania spoza korpusu

        "Jak ma na imię mój pies?", # nie mam psa :v
        "Gdzie jest szkoła w Sokołowie Małopolskim",
        "Kto był pierwszym królem polski",

    ]

    for q in test_queries:
        response = run_rag(q)
        print(f"Pytanie: \n {q}")
        print(f"Final Answer: \n {response}\n")
