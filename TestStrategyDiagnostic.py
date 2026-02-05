# Assignment by: Lydia Porter 4/04/25
# I revised this code to test for strep throat.
class Patient():
    """
    Description:
        A parent class for the disease classess
    
    Attributes:
        first_name: First name
        last_name: Last name
        nhs_number: Unique NHS number
        age: Age
        sex: Sex
        region: Region most relevant to the patient
        
    Methods:
        NA
    """
    
    def __init__ (self, nhs_number, first_name, last_name, age, sex, region):
        self.nhs_number = nhs_number
        self.first_name = first_name
        self.last_name = last_name
        self.age = age
        self.sex = sex
        self.region = region

from abc import ABC, abstractmethod

class Condition(object):
    """
    Description:
        An abstract parent class for the condition class
    
    Attributes:
        id: string
        name:string
        heart_rate_bpm: Heart rate in beats per minute
        pretest: float

    Methods:
        get_pretest: Get a probability from a database (hardcoded for now)
        generate_pretest: Calculate a probability from a set of symptoms
        enter_pretest: Allow the user to enter a probability
    
    """
    
    def __init__(self, id, name, heart_rate_bpm, pretest = 0):
        self.id = id
        self.name = name
        self.heart_rate_bpm = heart_rate_bpm
        self.pretest = pretest

    def get_pretest(self, disease):
            #SQL code here to access the medical database, using the 
            #'disease' key.
            #Imagine that we send and recieve back a value relevant to; 
            #id = covid19, Patient.region = Leeds, 
            #Patient.age = 55, Patient.sex = M
            pretest = 0.12
            return(pretest)

    @abstractmethod
    def generate_pretest(self):
        pass

    def enter_pretest(self, pretest_entered):
        self.pretest = pretest_entered

class Symptoms(Condition):
    """
    Description:
        An abstract class for the symptoms class
    
    Attributes:
        throat_pain: boolean
        temperature: float
        swollen_tonsils: boolean
        sore_throat: boolean
        nausea: boolean
        headaches: boolean
        body_aches: boolean

     Methods:
        NA
    """
    
    def __init__(self, throat_pain, temperature, swollen_tonsils, sore_throat, headaches, nausea, body_aches):
        #Initialize symptoms             
        #Condition.__init__(self, id, name, heart_rate_bpm, pretest)          
        self.throat_pain = throat_pain
        self.temperature = temperature
        self.swollen_tonsils = swollen_tonsils
        self.sore_throat = sore_throat
        self.nausea = nausea
        self.headaches = headaches
        self.body_aches = body_aches

class Strep(Symptoms):
    """
    Description:
        A class for the Strep class
    
    Attributes:
        continuous_cough: Does the patient have a continuous cough?
        covid_proximity: Has the patient been near to someone else with confirmed Covid19?
        taste_change: Has the patient's taste changed recently?
        vaccinated: Has the patient been vaccinated in the last 12 months?

     Methods:
        get_pretest: Get the pretest based upon suspected condition ID, region, age, and sex
        generate_pretest: Get the pretest based upon symptoms
        enter_pretest: Enter the pretest based upon experience
    """
    
    def __init__(self, continuous_cough=None, covid_proximity=None, taste_change=None, vaccinated=None):                   
        self.continuous_cough = continuous_cough
        
           
    def generate_pretest(self):
        score = 0

        if self.throat_pain:
            score += 1
        if self.temperature>39:
            score +=1
        if self.swollen_tonsils:
            score+=1
        if self.sore_throat:
            score +=1
        if self.headaches:
            score+=1
        if self.nausea:
            score+=1
        if self.body_aches:
            score+=1    
              
        pretest = score / 7
        if pretest < 0:
            pretest = 0
        
        pretest = round(pretest, 2)
        return(pretest)
    
class Test():
    """
    Description:
    
    Attributes:
        sensitivty: The test sensitivity, 0.0 - 1.0 (float)
        specificity: The test specificity, 0.0 - 1.0 (float)
        sensitivity_ci_upper: The upper 95% sensitvity confidence interval value
        sensitivity_ci_lower: The lower 95% sensitvity confidence interval value
        specificity_ci_upper: The upper 95% specificity confidence interval value
        specificity_ci_lower: The lower 95% specificity confidence interval value
        pretest: The pre-test (or 'prior') probability of disease (float)
        result: The result of the diagnostic test. Either positive or negative (string)

    Methods:
        __generate_posttest_general: Calculate post-test values (private)
        generate_posttest: Calculate post-test values using the above method, for the quoted, upper and lower values
    """

    def __init__(self, sensitivity, specificity, 
                  sensitivity_ci_upper, sensitivity_ci_lower, specificity_ci_upper,
                  specificity_ci_lower, pretest, result):
        
        """Initialise attributes"""
        self.sensitivity = sensitivity
        self.specificity = specificity
        self.sensitivity_ci_upper = sensitivity_ci_upper
        self.sensitivity_ci_lower = sensitivity_ci_lower
        self.specificity_ci_upper = specificity_ci_upper
        self.specificity_ci_lower = specificity_ci_lower
        self.pretest = pretest
        self.result = result
        
    def __generate_posttest_general(self, sensitivity_option, specificity_option, pretest, result):
        
        """Generate a post-test probability"""  
        lr_pos = sensitivity_option / (1 - specificity_option) 
        lr_neg = (1 - sensitivity_option) / specificity_option
        
        pre_odds = pretest / (1-pretest)
        post_odds_pos = pre_odds * lr_pos 
        post_odds_neg = pre_odds * lr_neg 
        post_pos = post_odds_pos / (1+post_odds_pos)
        post_neg = post_odds_neg / (1+post_odds_neg)
        
        if result == 'pos':
            return(round(post_pos, 3))
        
        if result == 'neg':
            return(round(post_neg, 3))
               
   
    def generate_posttest(self):

        #Generate results for each sens/spec level, given a pos or neg result,
        posttest_quoted = self.__generate_posttest_general(self.sensitivity, self.specificity, self.pretest, self.result)
        posttest_lower = self.__generate_posttest_general(self.sensitivity_ci_lower, self.specificity_ci_lower, self.pretest, self.result)
        posttest_upper = self.__generate_posttest_general(self.sensitivity_ci_upper, self.specificity_ci_upper, self.pretest, self.result)
                
        posttest_all = [posttest_quoted, posttest_lower, posttest_upper]
        
        return(posttest_all)
    
print("Strep Tests:")
patient1 = Strep()
pretest = patient1.get_pretest('strep')

test_for_strep = Test(sensitivity = 0.92, 
                        specificity = 0.90, 
                        sensitivity_ci_upper = 0.94, 
                        sensitivity_ci_lower = 0.90, 
                        specificity_ci_upper = 0.91, 
                        specificity_ci_lower = 0.89, 
                        pretest = pretest, 
                        result = 'pos')

posttest = test_for_strep.generate_posttest()
print("Based upon the test result, with a pre-test probability of " + 
str(pretest) + ', the post-test probability is ' + str(posttest[0]) + ' (' + 
str(posttest[1]) + '-' + str(posttest[2]) + ' 95% CI)')