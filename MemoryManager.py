import random

class MemoryManager:
    def __init__(self, total_size):
        self.memory = [0] * total_size
        self.total_size = total_size
        self.allocated_processes = {}
        self.next_fit_pointer = 0

    def display_memory(self):
        print(f"Mapa de Memória: {''.join(map(str, self.memory))}")

    def allocate(self, process_id, process_size, algorithm):
        start_index = -1

        if algorithm == 'first_fit':
            start_index = self._find_hole_first_fit(process_size)
        elif algorithm == 'next_fit':
            start_index = self._find_hole_next_fit(process_size)
        elif algorithm == 'best_fit':
            start_index = self._find_hole_best_fit(process_size)
        elif algorithm == 'worst_fit':
            start_index = self._find_hole_worst_fit(process_size)
        elif algorithm == 'quick_fit':
            start_index = self._find_hole_quick_fit(process_size)

        if start_index != -1:
            for i in range(start_index, start_index + process_size):
                self.memory[i] = 1
            self.allocated_processes[process_id] = {'start': start_index, 'size': process_size}
            print(f"SUCESSO: Processo {process_id} ({process_size} blocos) alocado no bloco {start_index}.")
            return True
        else:
            print(f"ERRO: Não há espaço contíguo suficiente para o Processo {process_id} ({process_size} blocos).")
            return False

    def deallocate(self, process_id):
        if process_id not in self.allocated_processes:
            print(f"ERRO: Processo {process_id} não encontrado na memória para desalocação.")
            return False

        info = self.allocated_processes.pop(process_id)
        start = info['start']
        size = info['size']

        for i in range(start, start + size):
            self.memory[i] = 0

        print(f"Processo {process_id} desalocado dos blocos {start} a {start + size - 1}.")
        return True

    def _find_hole_first_fit(self, size):
        count = 0
        for i in range(self.total_size):
            if self.memory[i] == 0:
                count += 1
            else:
                count = 0
            if count >= size:
                return i - size + 1
        return -1

    def _find_hole_next_fit(self, size):
        count = 0
        for i in range(self.next_fit_pointer, self.total_size):
            if self.memory[i] == 0:
                count += 1
            else:
                count = 0
            if count >= size:
                self.next_fit_pointer = (i + 1) % self.total_size
                return i - size + 1
        count = 0
        for i in range(self.next_fit_pointer):
            if self.memory[i] == 0:
                count += 1
            else:
                count = 0
            if count >= size:
                self.next_fit_pointer = (i + 1) % self.total_size
                return i - size + 1
        return -1

    def _find_hole_best_fit(self, size):
        holes = self._get_all_holes()
        best_hole = {'start': -1, 'size': float('inf')}
        for hole in holes:
            if hole['size'] >= size and hole['size'] < best_hole['size']:
                best_hole = hole
        return best_hole['start']

    def _find_hole_worst_fit(self, size):
        holes = self._get_all_holes()
        worst_hole = {'start': -1, 'size': -1}
        for hole in holes:
            if hole['size'] >= size and hole['size'] > worst_hole['size']:
                worst_hole = hole
        return worst_hole['start']

    def _find_hole_quick_fit(self, size):
        holes = self._get_all_holes()
        for hole in holes:
            if hole['size'] == size:
                return hole['start']
        return -1

    def _get_all_holes(self):
        holes = []
        i = 0
        while i < self.total_size:
            if self.memory[i] == 0:
                start = i
                count = 0
                while i < self.total_size and self.memory[i] == 0:
                    count += 1
                    i += 1
                holes.append({'start': start, 'size': count})
            else:
                i += 1
        return holes

    def calculate_external_fragmentation(self, min_process_size):
        holes = self._get_all_holes()
        small_holes = [h for h in holes if h['size'] < min_process_size]
        return len(small_holes)


def simulate(algorithm_name, memory_size, processes, num_operations):
    print(f"\n--- Simulação: {algorithm_name.upper()} ---\n")
    manager = MemoryManager(memory_size)
    process_ids = list(processes.keys())

    for i in range(num_operations):
        process_id = random.choice(process_ids)
        process_size = processes[process_id]
        print(f"\nOperação {i+1}: Processo {process_id} (tamanho {process_size})")

        if process_id in manager.allocated_processes:
            print(f"Processo {process_id} já está na memória. Desalocando...")
            manager.deallocate(process_id)
        else:
            print(f"Processo {process_id} não está na memória. Alocando...")
            manager.allocate(process_id, process_size, algorithm_name)

        manager.display_memory()

    frag = manager.calculate_external_fragmentation(min(processes.values()))
    print(f"\nFragmentação Externa (buracos menores que o menor processo): {frag} buracos\n")


if __name__ == "__main__":
    
    MEMORY_SIZE = 32
    PROCESSES = {
        'P1': 5, 'P2': 4, 'P3': 2, 'P4': 5, 'P5': 8,
        'P6': 3, 'P7': 5, 'P8': 8, 'P9': 2, 'P10': 6
    }
    NUM_OPERATIONS = 30
    ALGORITHMS = ['first_fit', 'next_fit', 'best_fit', 'worst_fit', 'quick_fit']

    for algo in ALGORITHMS:
        simulate(algo, MEMORY_SIZE, PROCESSES, NUM_OPERATIONS)
        input("\nPressione Enter para continuar...\n")
