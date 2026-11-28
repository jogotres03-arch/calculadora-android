# Calculadora Android (Kivy + Buildozer)

Versão mobile nativa da calculadora, construída com **Kivy** e compilada para Android via **Buildozer**.

## 📱 Recursos

- Interface touch-friendly otimizada para mobile
- Tema escuro Material Design
- Suporte a teclado físico (desktop)
- Operações: + − × ÷, %, ±, C, backspace
- Tratamento de erro (divisão por zero)
- Orientação retrato fixa
- Arquiteturas: arm64-v8a, armeabi-v7a

---

## 🛠️ Desenvolvimento Local

### Pré-requisitos

**Linux (Ubuntu/Debian) - Recomendado:**
```bash
# Instalar dependências do Buildozer
sudo apt update
sudo apt install -y git zip unzip openjdk-17-jdk python3-pip \
    build-essential libssl-dev libffi-dev python3-dev \
    libsqlite3-dev libbz2-dev zlib1g-dev libncurses5-dev \
    libgdbm-dev libnss3-dev libreadline-dev libsqlite3-dev \
    wget curl llvm libxml2-dev libxslt1-dev

# Instalar Buildozer
pip3 install --user buildozer cython

# Adicionar ao PATH
export PATH="$HOME/.local/bin:$PATH"
echo 'export PATH="$HOME/.local/bin:$PATH"' >> ~/.bashrc
source ~/.bashrc
```

**Windows:** Use **WSL2 (Ubuntu)** - o Buildozer não roda nativamente no Windows.

**macOS:**
```bash
brew install openjdk@17 python3
pip3 install buildozer cython
```

### Testar no Desktop
```bash
cd android_calculator
pip3 install kivy
python3 main.py
```

### Build Local (APK)
```bash
cd android_calculator
buildozer -v android debug
# APK gerado em: ./bin/calculadora-1.0.0-armeabi-v7a-debug.apk
```

### Build Release (para Play Store)
```bash
# Gerar keystore (faça isso UMA vez)
keytool -genkey -v -keystore my-release-key.keystore \
    -alias calculadora -keyalg RSA -keysize 2048 -validity 10000

# Editar buildozer.spec com as credenciais do keystore
# android.keystore_path = my-release-key.keystore
# android.keystore_password = sua_senha
# android.key_alias = calculadora
# android.key_password = sua_senha

buildozer -v android release
```

---

## ☁️ Build Automático via GitHub Actions (Recomendado)

**Não precisa de Linux local!** O GitHub compila para você.

### 1. Criar repositório no GitHub
```bash
git init
git add .
git commit -m "Calculadora Kivy inicial"
git branch -M main
git remote add origin https://github.com/SEU_USUARIO/calculadora-android.git
git push -u origin main
```

### 2. Ativar GitHub Actions
Vá em **Settings > Actions > General** e marque:
- ☑️ Allow all actions and reusable workflows
- ☑️ Allow GitHub Actions to create and approve pull requests

### 3. Push para disparar build
```bash
git push
```
O workflow `.github/workflows/build.yml` vai:
1. ✅ Baixar dependências
2. 🔨 Compilar APK debug
3. 📦 Publicar como **Artifact** (download na aba Actions)
4. 🏷️ Criar **Release** automático em tags `v*`

### 4. Baixar APK
- **Actions** → clique no run → **Artifacts** → `calculadora-apk`
- Ou **Releases** → Assets → `calculadora-1.0.0-arm64-v8a-debug.apk`

---

## 📂 Estrutura do Projeto

```
android_calculator/
├── main.py              # App principal (Kivy + KV language)
├── buildozer.spec       # Configuração do Buildozer
├── icon.png             # Ícone do app (512x512)
├── presplash.png        # Tela de carregamento (320x480+)
├── .github/
│   └── workflows/
│       └── build.yml    # GitHub Actions workflow
└── README.md            # Este arquivo
```

---

## 🎨 Personalização

### Ícone e Splash Screen
Substitua `icon.png` (512x512) e `presplash.png` (mínimo 320x480).

### Cores/Tema
Edite as propriedades `bg_color` / `bg_color_down` nas classes de botão no `main.py`:
```python
<NumberButton@CalcButton>:
    bg_color: 0.2, 0.2, 0.2, 1      # RGBA 0-1
    bg_color_down: 0.29, 0.29, 0.29, 1
```

### Permissões Android
Adicione em `buildozer.spec`:
```ini
android.permissions = INTERNET, ACCESS_NETWORK_STATE, VIBRATE
```

---

## 🐛 Troubleshooting

| Problema | Solução |
|----------|---------|
| `buildozer: command not found` | `export PATH="$HOME/.local/bin:$PATH"` |
| `Java version mismatch` | Use JDK 17 (`openjdk-17-jdk`) |
| `SDK license not accepted` | `android.accept_sdk_license = True` no spec |
| Build falha no GitHub | Verifique logs na aba **Actions** |
| APK não instala | Ative "Fontes desconhecidas" no Android |

---

## 📄 Licença

MIT - Use livremente.

---

## 🔗 Links Úteis

- [Kivy Documentation](https://kivy.org/doc/stable/)
- [Buildozer Documentation](https://buildozer.readthedocs.io/)
- [GitHub Actions for Android](https://docs.github.com/actions/use-cases-and-examples/building-and-testing/building-and-testing-android)
- [Material Design Colors](https://material.io/design/color/)