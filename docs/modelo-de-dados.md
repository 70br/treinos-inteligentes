 # Modelo de Dados — Treinos Inteligentes

## 1. Objetivo

Definir a estrutura inicial do banco de dados PostgreSQL da plataforma Treinos Inteligentes.

O banco será responsável por armazenar usuários, personal trainers, alunos, exercícios, fichas de treino e registros de evolução.

## 2. Tabelas principais

### 2.1. users

Armazena os dados básicos de acesso dos usuários.

Campos planejados:
- id: identificador único.
- name: nome do usuário.
- email: endereço de e-mail.
- password_hash: senha armazenada em formato protegido.
- role: tipo de usuário (personal ou aluno).
- created_at: data de criação da conta.

### 2.2. trainers

Armazena informações dos personal trainers.

Campos planejados:
- id: identificador único.
- user_id: referência ao usuário.
- professional_registration: registro profissional, quando aplicável.
- biography: descrição profissional.

### 2.3. students

Armazena informações dos alunos.

Campos planejados:
- id: identificador único.
- user_id: referência ao usuário.
- trainer_id: personal responsável.
- birth_date: data de nascimento, quando necessária.
- created_at: data de cadastro.

### 2.4. exercises

Armazena o catálogo de exercícios.

Campos planejados:
- id: identificador único.
- name: nome do exercício.
- description: descrição.
- muscle_group: grupo muscular.
- video_url: endereço de vídeo, quando disponível.

### 2.5. workout_plans

Armazena as fichas de treino criadas pelos personais.

Campos planejados:
- id: identificador único.
- trainer_id: personal responsável.
- student_id: aluno destinatário.
- name: nome da ficha.
- description: descrição.
- created_at: data de criação.

### 2.6. workout_days

Organiza os dias ou sessões de uma ficha de treino.

Campos planejados:
- id: identificador único.
- workout_plan_id: referência à ficha.
- name: identificação da sessão.
- order_number: ordem da sessão.

### 2.7. workout_exercises

Relaciona os exercícios às sessões de treino.

Campos planejados:
- id: identificador único.
- workout_day_id: referência à sessão.
- exercise_id: referência ao exercício.
- sets: quantidade de séries.
- repetitions: quantidade de repetições.
- rest_seconds: intervalo de descanso.
- order_number: ordem do exercício.

### 2.8. workout_logs

Registra a execução dos exercícios pelos alunos.

Campos planejados:
- id: identificador único.
- student_id: aluno.
- workout_exercise_id: exercício da ficha.
- performed_at: data da execução.
- sets_completed: séries realizadas.
- repetitions_completed: repetições realizadas.
- load: carga utilizada.

### 2.9. progress_records

Armazena registros de evolução dos alunos.

Campos planejados:
- id: identificador único.
- student_id: aluno.
- recorded_at: data do registro.
- weight: peso corporal, quando informado.
- notes: observações.

## 3. Relacionamentos

- Um usuário pode possuir um perfil de personal trainer ou aluno.
- Um personal trainer pode acompanhar vários alunos.
- Um aluno pode possuir várias fichas de treino.
- Uma ficha de treino pode conter várias sessões.
- Uma sessão pode conter vários exercícios.
- Um exercício pode aparecer em várias fichas.
- Um aluno pode possuir vários registros de execução.
- Um aluno pode possuir vários registros de evolução.

## 4. Regras de integridade

- Cada registro terá um identificador único.
- As relações entre tabelas utilizarão chaves estrangeiras.
- O e-mail dos usuários deverá ser único.
- Os dados obrigatórios deverão ser validados.
- Os registros deverão manter consistência entre usuários, alunos e personais.

## 5. Segurança e privacidade

- Senhas nunca serão armazenadas em texto puro.
- O acesso aos dados será controlado por permissões.
- Cada aluno poderá acessar somente seus próprios dados.
- O personal poderá acessar informações dos alunos vinculados a ele, conforme suas permissões.
- Os dados pessoais e informações relacionadas à saúde deverão receber proteção adequada.
- O tratamento de dados deverá respeitar a LGPD.

## 6. Evolução futura

O banco poderá receber novas tabelas para:
- Assinaturas e pagamentos.
- Notificações.
- Mensagens entre personal e aluno.
- Avaliações físicas.
- Histórico de medidas corporais.
- Relatórios e análises inteligentes.

## 7. Tecnologia

Banco de dados planejado: PostgreSQL.

O acesso será realizado pelo backend desenvolvido em Python com FastAPI.

## 8. Observação

Este é o modelo inicial do banco de dados. Os campos, relacionamentos e regras serão revisados durante a implementação e os testes do sistema.
