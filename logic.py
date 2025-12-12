#lógica del algoritmo
import random
import copy

class GeneticSolver:
    """
    Clase que implementa un Algoritmo Genético para resolver el juego Guess Code (Mastermind).
    """

    def __init__(self, target, pop_size=100, mutation_rate=0.1, max_generations=12):
        """
        Inicializa el solucionador genético.

        Args:
            target (list): El código secreto a adivinar (lista de 5 enteros).
            pop_size (int): Tamaño de la población.
            mutation_rate (float): Probabilidad de mutación por gen.
            max_generations (int): Número máximo de generaciones permitidas.
        """
        self.target = target
        self.pop_size = pop_size
        self.mutation_rate = mutation_rate
        self.max_generations = max_generations
        self.genes_posibles = list(range(9)) # 0-8
        self.longitud_cromosoma = 9

    def _generar_individuo(self):
        """Genera un individuo aleatorio (cromosoma)."""
        return [random.choice(self.genes_posibles) for _ in range(self.longitud_cromosoma)]

    def _calcular_fitness(self, individuo):
        """
        Calcula la aptitud de un individuo comparándolo con el target.
        
        Retorna:
            tuple: (fitness_score, exactos, parciales)
            - fitness_score: Puntuación numérica para el AG.
            - exactos: Número de colores correctos en posición correcta.
            - parciales: Número de colores correctos en posición incorrecta.
        """
        exactos = 0
        parciales = 0
        
        # Copias para no modificar los originales al marcar
        ind_copy = individuo[:]
        target_copy = self.target[:]
        
        # 1. Calcular aciertos exactos (Posición y Color)
        for i in range(self.longitud_cromosoma):
            if ind_copy[i] == target_copy[i]:
                exactos += 1
                # Marcar como usados para no contar en parciales
                ind_copy[i] = -1
                target_copy[i] = -2
        
        # 2. Calcular aciertos parciales (Solo Color)
        for i in range(self.longitud_cromosoma):
            if ind_copy[i] != -1: # Si no fue marcado como exacto
                if ind_copy[i] in target_copy:
                    parciales += 1
                    # Remover la primera ocurrencia del color en target para no contar doble
                    target_copy.remove(ind_copy[i])
                    target_copy.append(-2) # Mantener longitud
        
        # Ponderación: Exactos valen mucho más que parciales
        # Max fitness posible: 5 * 10 = 50 (si todos son exactos)
        fitness = (exactos * 10) + (parciales * 1)
        return fitness, exactos, parciales

    def _seleccion_torneo(self, poblacion_fitness, k=3):
        """Selecciona un individuo usando torneo."""
        torneo = random.sample(poblacion_fitness, k)
        # Retorna el individuo con mayor fitness del torneo
        mejor = max(torneo, key=lambda x: x[1])
        return mejor[0]

    def _cruce(self, padre1, padre2):
        """Realiza cruce de un punto entre dos padres."""
        punto_cruce = random.randint(1, self.longitud_cromosoma - 1)
        hijo1 = padre1[:punto_cruce] + padre2[punto_cruce:]
        hijo2 = padre2[:punto_cruce] + padre1[punto_cruce:]
        return hijo1, hijo2

    def _mutacion(self, individuo):
        """Aplica mutación a un individuo."""
        for i in range(self.longitud_cromosoma):
            if random.random() < self.mutation_rate:
                individuo[i] = random.choice(self.genes_posibles)
        return individuo

    def resolver(self):
        """
        Ejecuta el algoritmo genético.

        Retorna:
            dict: Resultados de la ejecución (historial, exito, mejor_final).
        """
        # Generar población inicial
        poblacion = [self._generar_individuo() for _ in range(self.pop_size)]
        historial = []
        
        for generacion in range(1, self.max_generations + 1):
            # Evaluar población
            poblacion_fitness = []
            for ind in poblacion:
                fit, exactos, parciales = self._calcular_fitness(ind)
                poblacion_fitness.append((ind, fit, exactos, parciales))
            
            # Ordenar por fitness descendente
            poblacion_fitness.sort(key=lambda x: x[1], reverse=True)
            
            mejor_ind, mejor_fit, mejor_exactos, mejor_parciales = poblacion_fitness[0]
            
            # Guardar datos de la generación
            historial.append({
                "generacion": generacion,
                "mejor_individuo": mejor_ind,
                "fitness": mejor_fit,
                "exactos": mejor_exactos,
                "parciales": mejor_parciales
            })
            
            # Verificar condición de victoria
            if mejor_exactos == self.longitud_cromosoma:
                return {
                    "exito": True,
                    "generaciones_usadas": generacion,
                    "historial": historial,
                    "mejor_final": mejor_ind
                }
            
            # Elitismo: El mejor pasa directo
            nueva_poblacion = [mejor_ind]
            
            # Generar resto de la nueva población
            while len(nueva_poblacion) < self.pop_size:
                padre1 = self._seleccion_torneo(poblacion_fitness)
                padre2 = self._seleccion_torneo(poblacion_fitness)
                
                hijo1, hijo2 = self._cruce(padre1, padre2)
                
                hijo1 = self._mutacion(hijo1)
                hijo2 = self._mutacion(hijo2)
                
                nueva_poblacion.append(hijo1)
                if len(nueva_poblacion) < self.pop_size:
                    nueva_poblacion.append(hijo2)
            
            poblacion = nueva_poblacion

        return {
            "exito": False,
            "generaciones_usadas": self.max_generations,
            "historial": historial,
            "mejor_final": poblacion_fitness[0][0]
        }
