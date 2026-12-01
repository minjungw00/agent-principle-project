# AI 에이전트 활용 원칙과 방법론

AI를 이용한 작업·탐구·학습에서 참고할 개인적인 원칙과 방법을 정리한다. 특정 모델이나 서비스의 사용법보다 오래 유지할 수 있는 기준에 집중한다.

## 문서

- [원칙](PRINCIPLES.md): 무엇을 지향하고 어떤 판단 기준을 유지하는가
- [방법론](METHODS.md): 목적과 상황에 따라 어떤 접근법을 선택하는가
- [구현](IMPLEMENTATION.md): 이를 실천하도록 환경을 구성하는 일반적인 방식
- [프로필](profiles/): 환경별로 상시 적용할 수 있는 선택적인 행동 지침
- [스킬](skills/): 방법론을 필요할 때 활용할 수 있도록 구성한 독립적인 수행 지침

원칙은 판단 기준, 방법론은 실천 방식, 구현은 이를 가능하게 하는 수단이다. 프로필과 스킬은 이를 환경에서 활용하는 선택적 지침이며, 각각 상시 행동 기준과 필요한 방법의 구체적인 수행을 지원한다. 이러한 구분은 독립적인 시스템이나 필수 절차를 뜻하지 않는다.

## 사용과 관리

원칙을 상황에 맞게 함께 고려하고, 목적 달성에 필요한 방법과 실현 수단을 선택한다. 모든 문서를 매번 에이전트에 전달하거나 모든 방법을 강제하지 않는다. 스킬은 사용자가 요청하거나 에이전트가 작업 목적에 적합하다고 판단할 때 선택할 수 있으며, 스킬을 사용하지 않아도 기존 문서와 독립형 프로필을 활용할 수 있다.

문서와 스킬에는 일반적으로 재사용할 내용을 남기고, 특정 프로젝트의 이력·도구 설치법·실험 기록은 포함하지 않는다. 의미 있는 기준이나 수행 지침이 달라질 때만 수정하며 Git 이력으로 변경을 추적한다. 환경별 지침과 스킬은 원칙과 방법론의 원본을 대신하지 않는다.

이 문서는 개인의 활용 기준이지 모든 사용자에게 적용되는 표준을 주장하지 않는다.

## 설치 및 배포

동일한 `skills/` 원본을 여러 에이전트 환경에서 사용한다. Codex와 Claude Code에는 플러그인, Gemini CLI에는 Extension으로 제공하고, OpenCode 등 Agent Skills 호환 환경에서는 직접 불러올 수 있다. 배포 형식은 환경별로 다르며 실제 호출과 실행 능력은 사용하는 모델과 호스트에 따른다.

### Codex 플러그인

[Agent Principles](plugin.json)는 이 저장소의 모든 [스킬](skills/)을 함께 설치할 수 있는 Skills-only 플러그인이다. [Agent Plugins 명세](https://agent-plugins.org/)의 루트 매니페스트를 사용하며, 스킬의 원본은 기존 `skills/`에 유지한다. 별도의 MCP 서버, 훅, 설치 스크립트는 포함하지 않는다.

#### 설치

플러그인 및 Marketplace를 지원하는 Codex CLI에서 다음 명령으로 [Marketplace](.agents/plugins/marketplace.json)를 등록한다.

```sh
codex plugin marketplace add minjungw00/agent-principle-project --ref main
codex plugin marketplace list
```

등록은 플러그인 설치와 구별된다. ChatGPT 데스크톱 앱을 재시작한 뒤 Codex의 Plugins Directory에서 `Agent Principles` Marketplace를 선택하고 `agent-principles`를 설치한다. 새 세션에서 필요한 스킬을 직접 요청하거나 에이전트가 상황에 따라 선택하도록 한다. 실제 탐색 및 설치 기능은 클라이언트와 버전에 따라 달라질 수 있다.

[스킬 활용형 AGENTS 프로필](profiles/AGENTS.with-skills.md)은 선택적으로 사용할 수 있다. 플러그인 설치만으로 상시 지침에 적용되지는 않는다. 기존 지침이 있다면 덮어쓰지 말고 필요한 내용을 통합한다. [프로필 사용 및 설계 기준](profiles/README.md)을 참고한다.

#### 업데이트

```sh
codex plugin marketplace upgrade agent-principles-marketplace
```

Marketplace를 갱신한 뒤 Plugins Directory에서 설치된 플러그인의 업데이트 상태를 확인한다. 필요한 경우 설치본을 갱신하고 새 세션에서 사용한다. GitHub의 변경이 캐시된 설치본에 즉시 반영된다고 가정하지 않는다.

플러그인 구조와 클라이언트별 사용 방법은 [OpenAI 공식 패키징 문서](https://developers.openai.com/plugins/build/plugins)를 참고한다. GitHub Marketplace를 통한 제공은 OpenAI 공식 Plugins Directory에 제출하거나 등록하는 것과는 별개다.

### Claude Code 플러그인

[플러그인 매니페스트](.claude-plugin/plugin.json)와 [Marketplace](.claude-plugin/marketplace.json)는 저장소 루트의 공통 스킬을 사용한다. 터미널에서 다음 명령을 실행한다.

```sh
claude plugin marketplace add minjungw00/agent-principle-project
claude plugin install agent-principles@agent-principles-marketplace
```

새 세션에서 필요한 스킬을 요청하거나 `/agent-principles:grill-me`, `/agent-principles:teach` 등으로 호출할 수 있다. Marketplace와 설치본 갱신은 다음 명령을 사용한다.

```sh
claude plugin marketplace update agent-principles-marketplace
claude plugin update agent-principles@agent-principles-marketplace
```

자세한 내용은 [Claude Code 플러그인 문서](https://code.claude.com/docs/en/plugins/create) 및 [플러그인 명령 참조](https://code.claude.com/docs/en/plugins/cli-reference)를 참고한다.

### Gemini CLI Extension

[Extension 매니페스트](gemini-extension.json)는 공통 `skills/`를 사용한다. Git과 Extension을 지원하는 Gemini CLI가 필요하다.

```sh
gemini extensions install https://github.com/minjungw00/agent-principle-project --ref main
gemini extensions list
```

CLI를 다시 시작한 뒤 `/skills list`로 스킬을 확인한다. 활성화 시 환경에 따라 동의가 필요할 수 있다. 업데이트는 터미널에서 다음 명령으로 수행하고 CLI를 다시 시작한다.

```sh
gemini extensions update agent-principles
```

자세한 내용은 [Gemini CLI Extension 참조](https://geminicli.com/docs/extensions/reference/) 및 [Agent Skills 문서](https://geminicli.com/docs/cli/skills/)를 참고한다.

### OpenCode 및 로컬 LLM

Ollama, LM Studio, vLLM 등은 모델 실행 환경이며, 스킬의 탐색·선택·로드와 작업 수행은 이를 지원하는 에이전트 호스트가 담당한다. OpenCode와 같은 호스트를 로컬 모델에 연결하고 공통 스킬을 사용할 수 있다. 모델과 호스트의 도구 호출·컨텍스트 처리 능력에 따라 활용 가능성이 달라진다.

OpenCode에서 공통 원본을 직접 사용하려면 저장소를 로컬에 내려받는다.

```sh
git clone https://github.com/minjungw00/agent-principle-project.git
```

각 스킬 디렉터리(`<name>/SKILL.md`)를 사용자 전역 `~/.config/opencode/skills/` 또는 작업 프로젝트의 `.opencode/skills/`에 복사하거나 연결한다. 기존 스킬의 이름이 겹치는 경우 임의로 덮어쓰지 않는다. 복사본은 원본 변경 시 별도로 갱신해야 한다.

관리 문서인 `skills/README.md`는 스킬로 복사하지 않는다. 별도의 로컬 LLM 전용 플러그인이나 실행 코드는 제공하지 않는다. 자세한 내용은 [OpenCode Skills](https://opencode.ai/docs/skills/)와 [모델 설정](https://opencode.ai/docs/models/)을 참고한다.

### ChatGPT 개인 플러그인 및 ZIP 패키지

[GitHub Releases](https://github.com/minjungw00/agent-principle-project/releases)에서 버전별 `agent-principles-vX.Y.Z.zip`과 `SHA256SUMS`를 내려받을 수 있다. ZIP 루트에는 범용 `plugin.json`, `LICENSE`, 개별 스킬 디렉터리 전체가 포함된다. 원칙·방법론 문서, 프로필, 다른 플랫폼의 매니페스트와 개발 도구는 포함하지 않는다.

ZIP 업로드 기능을 제공하는 계정이나 워크스페이스에서는 해당 플러그인 설치·업데이트 기능으로 패키지를 사용한다. 개인 계정의 Plugin Creator를 이용할 때에는 이 패키지 또는 같은 버전의 스킬 원본을 입력 자료로 사용할 수 있다. 실제 업로드와 갱신 지원 여부는 계정 및 환경의 권한에 따른다. GitHub Release 게시만으로 ChatGPT 계정에 설치되거나 자동으로 갱신되지는 않는다.

`sha256sum --check SHA256SUMS`(Linux 등)로 다운로드한 ZIP의 체크섬을 확인할 수 있다. 공식 Plugins Directory 제출에는 별도의 요건과 검토 절차가 적용된다.

### 공통 프로필 및 버전 관리

플러그인이나 Extension 설치만으로 프로필이 상시 적용되지는 않는다. 환경에 적합한 지침 파일로 [프로필](profiles/)을 선택적으로 적용한다. 기존 지침을 임의로 덮어쓰지 않는다.

현재 배포 원본은 `main` 브랜치이며 고정된 릴리스를 보장하지 않는다. 공통 스킬의 의미 있는 배포 변경 시 [Agent Plugins](plugin.json), [Claude Code](.claude-plugin/plugin.json), [Gemini CLI](gemini-extension.json) 매니페스트의 버전을 함께 갱신한다. 필요해지면 태그나 특정 커밋으로 배포 원본을 고정한다. 각 환경의 설치본은 해당 업데이트 절차에 따라 갱신한다. 플랫폼별 공식 디렉터리나 갤러리 등록은 별도 절차다.

### 검증 및 릴리스

[CI](.github/workflows/ci.yml)는 `main` 푸시와 PR에서 정적 검증 및 패키지 생성을 확인한다. [릴리스 워크플로](.github/workflows/release.yml)는 버전 태그의 푸시, `main`에서의 명시적인 수동 실행 또는 첫 줄이 `release: vX.Y.Z`인 릴리스 커밋에서만 배포한다. 일반 커밋으로 자동 릴리스하지 않는다.

로컬에서 동일한 검사를 수행하려면 Python 3.12 환경에서 다음을 실행한다.

```sh
python -m pip install -r scripts/requirements.txt
python scripts/validate.py
python scripts/package.py
```

생성된 `dist/`는 커밋하지 않는다. 검증은 매니페스트 및 스킬 메타데이터, 로컬 링크, 방법론 대응, 라이선스, 버전, ZIP 구성과 체크섬을 대상으로 하며 실제 모델 행동이나 설치 호환성을 보장하지 않는다.

릴리스 시 세 매니페스트의 버전을 일치시키고 CI 검증 결과를 확인한다. 예를 들어 버전이 `0.1.1`이라면 해당 커밋에 `v0.1.1` 태그를 생성해 푸시한다.

```sh
git tag v0.1.1
git push origin v0.1.1
```

또는 GitHub Actions의 Release 워크플로를 `main`에서 해당 태그를 입력하여 실행한다. 태그가 없으면 검증한 커밋에 새 태그를 만들며, 기존 태그나 릴리스를 덮어쓰지 않는다. 릴리스는 태그와 매니페스트 버전을 확인한 후 ZIP과 체크섬을 GitHub Release에 게시한다.

## 라이선스

이 저장소의 문서와 지침은 [MIT 라이선스](LICENSE)에 따라 제공한다.
