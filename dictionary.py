import os
import csv
from pathlib import Path
from zipfile import ZipFile
import zipfile
from hashtable import HashTable

class Dictionary:
    
    def load_definitions(self, csv_file: str) -> None:
        # TODO: implement me
        pass

    def load_translations(self, directory: str) -> None:
        # TODO: implement me
        pass

    def define(self, word: str) -> None:
        # TODO: implement me
        pass

    def translate(self, word: str, language: str) -> None:
        # TODO: implement me
        pass
        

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
    dictionary.translate(word, lang)
    
if __name__ == "__main__":
    main()

