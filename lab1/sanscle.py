import random
import math
from collections import Counter

# Simplification : Utilisez votre propre méthode pour charger ou définir les fréquences de quadgrammes.
quadgrams = {"YOUR": 0.01, "QUAD": 0.02}  # Exemple fictif

# Fonction pour générer une clé aléatoire
def get_random_key(alphabet):
    key = list(alphabet)
    random.shuffle(key)
    return ''.join(key)

# Fonction pour appliquer une clé de chiffrement/déchiffrement
def apply_key(text, key, alphabet):
    key_map = {original: substitute for original, substitute in zip(alphabet, key)}
    return ''.join(key_map.get(char.upper(), char) for char in text)

# Calcule la fitness d'une clé basée sur les fréquences de quadgrammes
def calculate_fitness(text, quadgrams):
    score = 0
    for i in range(len(text) - 4):
        quadgram = text[i:i+4]
        if quadgram in quadgrams:
            score += math.log(quadgrams[quadgram])
    return score

# Exemple d'utilisation de l'algorithme génétique pour le déchiffrement
def genetic_algorithm(ciphertext, alphabet, quadgrams, generations=100, population_size=100, mutation_rate=0.01):
    population = [get_random_key(alphabet) for _ in range(population_size)]
    
    for generation in range(generations):
        # Évaluation de la fitness
        fitness_scores = [calculate_fitness(apply_key(ciphertext, key, alphabet), quadgrams) for key in population]
        
        # Sélection des meilleurs individus
        population = [key for _, key in sorted(zip(fitness_scores, population), key=lambda x: x[0], reverse=True)]
        
        # Croisement et mutation
        next_generation = population[:2]  # Conserve les 2 meilleures clés
        while len(next_generation) < population_size:
            parent1, parent2 = random.sample(population[:10], 2)  # Sélection aléatoire parmi les 10 meilleurs
            child = parent1[:len(parent1)//2] + parent2[len(parent1)//2:]  # Croisement simple
            
            # Mutation
            if random.random() < mutation_rate:
                mutation_point = random.randint(0, len(child) - 1)
                child = child[:mutation_point] + random.choice(alphabet) + child[mutation_point+1:]
            
            next_generation.append(child)
        
        population = next_generation
    
    # Applique la meilleure clé trouvée au texte chiffré
    best_key = population[0]
    decrypted_text = apply_key(ciphertext, best_key, alphabet)
    return decrypted_text, best_key