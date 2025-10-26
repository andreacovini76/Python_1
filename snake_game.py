import pygame
import random
import sys

# Inizializza Pygame
pygame.init()

# Costanti
LARGHEZZA = 800
ALTEZZA = 600
DIMENSIONE_BLOCCO = 20
VELOCITA = 10

# Colori
NERO = (0, 0, 0)
BIANCO = (255, 255, 255)
ROSSO = (255, 0, 0)
VERDE = (0, 255, 0)
BLU = (0, 0, 255)

# Direzioni
SU = (0, -1)
GIU = (0, 1)
SINISTRA = (-1, 0)
DESTRA = (1, 0)


class Snake:
    def __init__(self):
        # Posizione iniziale al centro dello schermo
        self.posizioni = [(LARGHEZZA // 2, ALTEZZA // 2)]
        self.direzione = DESTRA
        self.crescere = False

    def get_testa(self):
        return self.posizioni[0]

    def muovi(self):
        testa_x, testa_y = self.get_testa()
        dir_x, dir_y = self.direzione

        # Calcola nuova posizione della testa
        nuova_testa = (
            testa_x + (dir_x * DIMENSIONE_BLOCCO),
            testa_y + (dir_y * DIMENSIONE_BLOCCO)
        )

        self.posizioni.insert(0, nuova_testa)

        # Se non deve crescere, rimuovi l'ultimo segmento
        if not self.crescere:
            self.posizioni.pop()
        else:
            self.crescere = False

    def cambia_direzione(self, nuova_direzione):
        # Previeni il movimento nella direzione opposta
        if (nuova_direzione[0] * -1, nuova_direzione[1] * -1) != self.direzione:
            self.direzione = nuova_direzione

    def cresci(self):
        self.crescere = True

    def controlla_collisione(self):
        testa = self.get_testa()

        # Collisione con i bordi
        if (testa[0] < 0 or testa[0] >= LARGHEZZA or
            testa[1] < 0 or testa[1] >= ALTEZZA):
            return True

        # Collisione con se stesso
        if testa in self.posizioni[1:]:
            return True

        return False

    def disegna(self, superficie):
        for posizione in self.posizioni:
            rect = pygame.Rect(posizione[0], posizione[1],
                             DIMENSIONE_BLOCCO, DIMENSIONE_BLOCCO)
            pygame.draw.rect(superficie, VERDE, rect)
            pygame.draw.rect(superficie, BIANCO, rect, 1)


class Cibo:
    def __init__(self):
        self.posizione = (0, 0)
        self.genera()

    def genera(self):
        # Genera cibo in una posizione casuale sulla griglia
        x = random.randint(0, (LARGHEZZA // DIMENSIONE_BLOCCO) - 1) * DIMENSIONE_BLOCCO
        y = random.randint(0, (ALTEZZA // DIMENSIONE_BLOCCO) - 1) * DIMENSIONE_BLOCCO
        self.posizione = (x, y)

    def disegna(self, superficie):
        rect = pygame.Rect(self.posizione[0], self.posizione[1],
                          DIMENSIONE_BLOCCO, DIMENSIONE_BLOCCO)
        pygame.draw.rect(superficie, ROSSO, rect)


class Gioco:
    def __init__(self):
        self.schermo = pygame.display.set_mode((LARGHEZZA, ALTEZZA))
        pygame.display.set_caption('Snake Game')
        self.orologio = pygame.time.Clock()
        self.font = pygame.font.Font(None, 36)
        self.reset()

    def reset(self):
        self.snake = Snake()
        self.cibo = Cibo()
        self.punteggio = 0
        self.game_over = False

    def gestisci_eventi(self):
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                return False
            elif evento.type == pygame.KEYDOWN:
                if self.game_over:
                    if evento.key == pygame.K_SPACE:
                        self.reset()
                    elif evento.key == pygame.K_ESCAPE:
                        return False
                else:
                    if evento.key == pygame.K_UP:
                        self.snake.cambia_direzione(SU)
                    elif evento.key == pygame.K_DOWN:
                        self.snake.cambia_direzione(GIU)
                    elif evento.key == pygame.K_LEFT:
                        self.snake.cambia_direzione(SINISTRA)
                    elif evento.key == pygame.K_RIGHT:
                        self.snake.cambia_direzione(DESTRA)
        return True

    def aggiorna(self):
        if not self.game_over:
            self.snake.muovi()

            # Controlla se il serpente ha mangiato il cibo
            if self.snake.get_testa() == self.cibo.posizione:
                self.snake.cresci()
                self.cibo.genera()
                self.punteggio += 10

            # Controlla collisioni
            if self.snake.controlla_collisione():
                self.game_over = True

    def disegna(self):
        self.schermo.fill(NERO)

        if not self.game_over:
            self.snake.disegna(self.schermo)
            self.cibo.disegna(self.schermo)

            # Mostra punteggio
            testo_punteggio = self.font.render(f'Punteggio: {self.punteggio}',
                                               True, BIANCO)
            self.schermo.blit(testo_punteggio, (10, 10))
        else:
            # Schermata Game Over
            testo_game_over = self.font.render('GAME OVER!', True, ROSSO)
            testo_punteggio = self.font.render(f'Punteggio Finale: {self.punteggio}',
                                               True, BIANCO)
            testo_riprova = self.font.render('SPAZIO per rigiocare - ESC per uscire',
                                            True, BIANCO)

            self.schermo.blit(testo_game_over,
                            (LARGHEZZA // 2 - 100, ALTEZZA // 2 - 50))
            self.schermo.blit(testo_punteggio,
                            (LARGHEZZA // 2 - 150, ALTEZZA // 2))
            self.schermo.blit(testo_riprova,
                            (LARGHEZZA // 2 - 250, ALTEZZA // 2 + 50))

        pygame.display.flip()

    def esegui(self):
        in_esecuzione = True
        while in_esecuzione:
            in_esecuzione = self.gestisci_eventi()
            self.aggiorna()
            self.disegna()
            self.orologio.tick(VELOCITA)

        pygame.quit()
        sys.exit()


if __name__ == '__main__':
    gioco = Gioco()
    gioco.esegui()
