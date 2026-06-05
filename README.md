# expense-tracker-dockerized

練習 Docker 與 Docker Compose 基礎，將全端記帳應用拆成三個獨立 container 運行。

## 技術棧

- 前端：HTML / CSS / JavaScript（nginx 提供服務）
- 後端：FastAPI（Python）
- 資料庫：PostgreSQL

## 使用 Podman（替代 Docker）

若環境使用 Podman，請先完成以下設定：

```bash
# 安裝 podman-compose
brew install podman-compose

# 加入 alias（加到 ~/.zshrc 後重啟 terminal）
alias docker=podman
alias docker-compose=podman-compose
```

設定完成後，後續所有 `docker` 指令皆可正常使用，無需額外調整。

## 快速啟動

```bash
cp .env.example .env
docker compose up --build
```

- 前端：http://localhost:3000
- 後端 API：http://localhost:8000

## 注意事項

- `.env` 已加入 `.gitignore`，啟動前請先從 `.env.example` 複製
- 資料透過 named volume（`db_data`）持久化，重啟後資料仍在
- 若要清除資料：`docker compose down -v`

## 專案結構

```
Expense-Tracker-Dockerized/
├── .env                    ← 本機環境變數（git-ignored）
├── .env.example            ← 範本，clone 後複製為 .env
├── docker-compose.yml
├── db/
│   └── init.sql            ← 資料表初始化
├── backend/
│   ├── Dockerfile
│   ├── main.py
│   └── requirements.txt
└── frontend/
    ├── Dockerfile
    ├── index.html
    ├── style.css
    └── app.js
```

## 常用指令

```bash
# 第一次啟動（build image 並啟動）
docker compose up --build

# 背景執行
docker compose up -d

# 停止（資料保留）
docker compose down

# 停止並刪除資料
docker compose down -v

# 進入 container
docker exec -it <container_name> sh

# 查看運行中的 container
docker ps
```

## 練習重點

- 為三個服務各撰寫 Dockerfile
- 透過 docker-compose.yml 一鍵啟動所有服務
- Custom bridge network：container 間以 service name 互相溝通
- Named volume：資料庫資料持久化
- Healthcheck 與 depends_on：控制服務啟動順序
