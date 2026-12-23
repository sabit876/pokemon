import datetime
from random import randint
import requests
from datetime import datetime, timedelta 

class Pokemon:
    pokemons = {}


    # Инициализация объекта (конструктор)
    def __init__(self, pokemon_trainer):
        self.hp = randint(50, 100)
        self.power = randint(30,70)
        self.pokemon_trainer = pokemon_trainer   
        self.pokemon_number = randint(1,1000)
        self.img = self.get_img()
        self.name = self.get_name()
        self.ability = self.ability()
        self.last_feed_time = datetime.now()
        

        Pokemon.pokemons[pokemon_trainer] = self


    def ability(self):
        url = f'https://pokeapi.co/api/v2/pokemon/{self.pokemon_number}'
        response = requests.get(url)
        if response.status_code == 200:
            data = response.json()
            return (data['abilities'][0]['ability']['name'])
        else:
            return "Pikachu ability"

        
    # Метод для получения картинки покемона через API
    def get_img(self):
        url = f'https://pokeapi.co/api/v2/pokemon/{self.pokemon_number}'
        response = requests.get(url)
        if response.status_code == 200:
            data = response.json()
            return (data['sprites']['other']['official-artwork']['front_default'])
        else:
            return "https://imgbin.com/png/fchyigwZ/pikachu-pikachu-enjoying-a-mug-png"
    
    # Метод для получения имени покемона через API
    def get_name(self):
        url = f'https://pokeapi.co/api/v2/pokemon/{self.pokemon_number}'
        response = requests.get(url)
        if response.status_code == 200:
            data = response.json()
            return (data['forms'][0]['name'])
        else:
            return "Pikachu"


    # Метод класса для получения информации
    def info(self):
        return f"Имя твоего покемона: {self.name}.\nЗдоровье: {self.hp}.\nСила: {self.power}.\nСпособность: {self.ability}.\nПоследнее кормление: {self.last_feed_time.strftime('%Y-%m-%d %H:%M:%S')}.\nКласс покемона: {self.__class__.__name__}.\nТренер покемона: @{self.pokemon_trainer}."

    # Метод класса для получения картинки покемона
    def show_img(self):
        return self.img

    
    def feed(self, feed_interval=20, hp_increase=10):
        current_time = datetime.now()
        delta_time = timedelta(seconds=feed_interval)
        if (current_time - self.last_feed_time) > delta_time:
            self.hp += hp_increase
            self.last_feed_time = current_time
            return f"Здоровье покемона увеличено. Текущее здоровье: {self.hp}"
        else:
            return f"Следующее время кормления покемона: {self.last_feed_time + delta_time}"

    
    def attack(self, enemy):
        if isinstance(enemy, Wizard):
            chance = randint(1, 5)

            if chance == 1:
                return "Покемон-волшебник применил щит в сражении"
        
        if enemy.hp > self.power:
            enemy.hp -= self.power
            return f"Сражение @{self.pokemon_trainer} с @{enemy.pokemon_trainer}"
        else:
            enemy.hp = 0
            return f"Противник {enemy.pokemon_trainer} побежден.\nПобедил {self.pokemon_trainer} с покемоном {self.name}.\nОсталось здоровья: {self.hp}.\nОсталось здоровья противника: {enemy.hp}."




class Wizard(Pokemon):
    def __init__(self, pokemon_trainer):
        super().__init__(pokemon_trainer)
        def attack(self, enemy) -> str:
            return super().attack(enemy)



class Fighter(Pokemon):
    def __init__(self, pokemon_trainer):
       super().__init__(pokemon_trainer)
       self.super_power = 0 
        
        

    def attack(self, enemy):
        self.super_power = randint(10, 15)
        self.power += self.super_power
        result = super().attack(enemy)
        self.power -= self.super_power
        return result + f"\n{self.name} использовал суперсилу и увеличил свою силу на {self.super_power} единиц."








