from abc import ABC, abstractmethod

class Polarity(ABC):
    @abstractmethod
    def determine_polarity(self):
        pass

class Positive(Polarity):
    def determine_polarity(self):
        print("This text expresses positive attitudes toward the main idea.")

class Neutral(Polarity):
    def determine_polarity(self):
        print("This text is neutral.")

class Negative(Polarity):
    def determine_polarity(self):
        print("This text expresses negative attitudes toward the main idea.")

class Factory:
    @staticmethod
    def determine_polarity(polarity):
        if polarity == "Positive":
            return Positive()
        elif polarity == "Neutral":
            return Neutral()
        elif polarity == "Negative":
            return Negative()
        else:
            return None

positive = Factory.determine_polarity("Positive")
positive.determine_polarity()

neutral = Factory.determine_polarity("Neutral")
neutral.determine_polarity()

negative = Factory.determine_polarity("Negative")
negative.determine_polarity()