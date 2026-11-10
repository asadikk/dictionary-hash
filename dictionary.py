import os
import csv
from pathlib import Path
from zipfile import ZipFile
import zipfile
from hashtable import HashTable

class Dictionary:
    def __init__(self):
        self.english_table: HashTable = HashTable(max_load_factor=0.80) # This was modulated for testing in part 4
        self.arabic_table: HashTable = HashTable()
        self.mandarin_table: HashTable = HashTable()
        self.french_table: HashTable = HashTable()
        self.german_table: HashTable = HashTable()
        self.russian_table: HashTable = HashTable()
        self.spanish_table: HashTable = HashTable()
        self.turkish_table: HashTable = HashTable()

    
    def load_definitions(self, csv_file: str) -> None:
        with open(csv_file, newline="") as file:
            reader = csv.DictReader(file)

            for row in reader:
                word = row["word"]
                part = row["part_of_speech"]
                definition = row["definition"]

                definitions = self.english_table.get(word)
                if definitions is None:
                    definitions = {}
                    self.english_table.insert(word, definitions)

                if part not in definitions:
                    definitions[part] = []

                definitions[part].append(definition)


    def load_translations(self, directory: str) -> None:
        csv_names: list[str] = os.listdir(directory)
        directory = Path(directory)

        for name in csv_names:
            split_string: str = name[8:]
            lang_name: str = split_string.replace(" ", ".").split(".")[0]

            with open(directory / name, newline="") as file:
                reader: csv.DictReader = csv.DictReader(file)

                for row in reader:
                    english_key = row["word_en"]
                    translation = row["translation"]
                    meaning = row["sense"]

                    if lang_name.lower() == "arabic":
                        if self.arabic_table.get(english_key) is None:
                            self.arabic_table.insert(english_key, {})
                        table = self.arabic_table

                    elif lang_name.lower() == "chinese":
                        table = self.mandarin_table

                    elif lang_name.lower() == "french":
                        table = self.french_table

                    elif lang_name.lower() == "german":
                        table = self.german_table

                    elif lang_name.lower() == "russian":
                        table = self.russian_table

                    elif lang_name.lower() == "spanish":
                        table = self.spanish_table

                    elif lang_name.lower() == "turkish":
                        table = self.turkish_table

                    else:
                        continue

                    translations = table.get(english_key)

                    if translations is None:
                        translations = {}
                        table.insert(english_key, translations)

                    translations[translation] = meaning

                    

    def define(self, word: str) -> None:
        if self.english_table.get(word) is None:
            return None

        for part in self.english_table.get(word):
            print(f"({part})")
            for element in self.english_table.get(word)[part]:
                print(f"- {element}")

        
    def translate(self, word: str, language: str) -> None:
        tables = {
            "cmn": self.mandarin_table,
            "ar": self.arabic_table,
            "fr": self.french_table,
            "de": self.german_table,
            "ru": self.russian_table,
            "es": self.spanish_table,
            "tr": self.turkish_table
        }

        if tables.get(language, None) is None:
            print("Sorry, Mr. Kenison does not offer that language, meet him at KEC and ask if he can add it.")
            return None

        table = tables.get(language.lower())

        if table.get(word) is None:
            print("sorry, word not found in our records.")
            return None

        senses = {}

        for translation, sense in table.get(word).items():
            if sense not in senses:
                senses[sense] = []

            senses[sense].append(translation)

        for sense, words in senses.items():
            print(f"{sense}: {', '.join(words)}")
        

def main() -> None:

    if not Path("wiktionary.csv").exists():
        csv_file = "wiktionary.csv"
        print(f"Extracting {csv_file} from wiktionary.zip...", end="")
        with zipfile.ZipFile("wiktionary.zip", "r") as f:
            csv_file = f.extract("wiktionary.csv", ".")
            print(f"Done.")

    dictionary = Dictionary()
    dictionary.load_definitions("wiktionary.csv")
    
    word = input("Enter a word to look up: ")
    dictionary.define(word)

    dictionary.load_translations("translations/")
    lang = input("Enter a language translate into: ")
    # the pool of valid entries is: ar, cmn, fr, de, ru, es, tr
    dictionary.translate(word, lang)

    # dictionary.english_table.my_stats()      (This was used during performance analysis)


    
if __name__ == "__main__":
    main()

