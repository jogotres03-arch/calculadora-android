# Calculadora Android (Kotlin)

Uma calculadora simples e elegante para Android, desenvolvida em Kotlin com interface moderna.

## Funcionalidades

- **Operações básicas**: Soma (+), Subtração (−), Multiplicação (×), Divisão (÷), Porcentagem (%)
- **Interface responsiva** com GridLayout
- **Tema escuro** elegante com cores personalizadas
- **Feedback visual** nos botões (estado pressionado)
- **Tratamento de erros**: Divisão por zero exibe "Erro"
- **Formatação inteligente**: Remove zeros desnecessários (ex: 5.0 → 5)

## Estrutura do Projeto

```
calculadora-android/
├── app/
│   ├── src/main/
│   │   ├── java/com/exemplo/calculadora/
│   │   │   └── MainActivity.kt          # Lógica principal
│   │   ├── res/
│   │   │   ├── layout/
│   │   │   │   └── activity_main.xml    # Layout da interface
│   │   │   ├── values/
│   │   │   │   ├── colors.xml           # Paleta de cores
│   │   │   │   ├── strings.xml          # Strings
│   │   │   │   ├── styles.xml           # Estilos dos botões
│   │   │   │   └── themes.xml           # Tema da aplicação
│   │   │   └── drawable/
│   │   │       ├── display_background.xml
│   │   │       ├── btn_number_background.xml
│   │   │       ├── btn_operator_background.xml
│   │   │       ├── btn_equal_background.xml
│   │   │       └── btn_clear_background.xml
│   │   └── AndroidManifest.xml
│   ├── build.gradle.kts
│   └── proguard-rules.pro
├── build.gradle.kts
├── settings.gradle.kts
├── gradle.properties
├── gradlew
├── gradlew.bat
└── README.md
```

## Como Executar

### Pré-requisitos
- **Android Studio** (recomendado) ou **JDK 17+** + **Android SDK**
- **Gradle 8.4+** (incluído via wrapper)

### Opção 1: Android Studio (Recomendado)
1. Abra o Android Studio
2. Selecione "Open an Existing Project"
3. Navegue até a pasta `calculadora-android`
4. Aguarde o Gradle sincronizar
5. Conecte um dispositivo Android ou inicie um emulador
6. Clique em **Run** (▶️) ou pressione `Shift + F10`

### Opção 2: Linha de Comando
```bash
# Linux/macOS
cd calculadora-android
./gradlew installDebug

# Windows
cd calculadora-android
gradlew.bat installDebug
```

### Opção 3: Gerar APK
```bash
# Debug APK
./gradlew assembleDebug

# Release APK (não assinado)
./gradlew assembleRelease
```
O APK será gerado em: `app/build/outputs/apk/debug/app-debug.apk`

## Tecnologias Utilizadas

- **Kotlin** - Linguagem principal
- **Android SDK** - API 24+ (Android 7.0 Nougat)
- **Material Components** - Componentes de UI
- **ConstraintLayout + GridLayout** - Layout responsivo
- **View Binding** - Acesso seguro às views

## Capturas de Tela

A calculadora possui:
- Display escuro com texto verde neon (estilo terminal)
- Botões numéricos em cinza escuro
- Botões de operadores em roxo/azul
- Botão de igual em verde
- Botão limpar em vermelho
- Animações de pressionamento suaves

## Licença

Este projeto é de uso livre para fins educacionais.