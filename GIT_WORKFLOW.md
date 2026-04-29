# Git 团队协作流程

> 每人一台电脑，通过 Git 仓库协同开发

---

## 🎯 协作架构

```
┌─────────────────────────────────────────────────────────────┐
│                      远程 Git 仓库                            │
│                  (GitHub/GitLab/Gitee)                       │
│                         ↑↓                                   │
│           ┌─────────────┼─────────────┐                      │
│           ↓             ↓             ↓                      │
│      成员 A 电脑    成员 B 电脑    成员 C 电脑               │
│      (feature/login) (feature/home) (feature/device)        │
└─────────────────────────────────────────────────────────────┘
```

---

## 📋 第一步：创建远程仓库

### 方案 A: GitHub（推荐）

1. 访问 https://github.com/new
2. 填写仓库名：`qianxin-automation`
3. 选择 Private（私有）
4. 创建仓库

### 方案 B: 公司内部 GitLab

联系 IT 创建项目仓库

---

## 📋 第二步：初始化并推送代码

在你电脑上执行：

```bash
# 1. 进入项目目录
cd c:\Users\zhang\WorkBuddy\20260325153437\app-automation\

# 2. 初始化 Git
git init

# 3. 添加所有文件
git add .

# 4. 提交
git commit -m "init: Appium automation framework"

# 5. 关联远程仓库（替换为你的仓库地址）
git remote add origin https://github.com/你的用户名/qianxin-automation.git

# 6. 推送代码
git push -u origin main
```

---

## 📋 第三步：成员接入

### 发给成员的操作指南

```
📢 自动化项目接入指南

1. 克隆代码
   git clone https://github.com/你的用户名/qianxin-automation.git
   cd qianxin-automation

2. 创建你的开发分支
   git checkout -b feature/你的模块名
   例如: git checkout -b feature/login

3. 安装依赖
   pip install -r requirements.txt

4. 复制模板开始开发
   cp -r modules/template modules/你的模块名

5. 编写用例...

6. 提交代码
   git add .
   git commit -m "feat: add xxx module"
   git push origin feature/你的模块名
```

---

## 🔄 日常开发流程

### 成员每日工作流程

```bash
# 1. 开始工作前 - 拉取最新代码
git checkout main
git pull origin main

# 2. 切换到个人分支
git checkout feature/你的模块名

# 3. 合并主分支更新（如果有）
git merge main

# 4. 开发...编写用例...

# 5. 提交代码
git add .
git commit -m "feat: add test case for xxx"
git push origin feature/你的模块名

# 6. 一天结束或功能完成 - 提 PR/MR
# 在 GitHub/GitLab 上创建 Pull Request
```

---

## 👥 分支管理策略

### 分支命名规范

| 分支类型 | 命名 | 示例 |
|---------|------|------|
| 主分支 | `main` | main |
| 功能分支 | `feature/模块名` | feature/login |
| 修复分支 | `fix/问题描述` | fix/timeout-issue |
| 发布分支 | `release/版本号` | release/v1.0.0 |

### 成员分支分配

| 成员 | 负责模块 | 分支名 |
|------|----------|--------|
| 成员 A | 登录/注册 | feature/login |
| 成员 B | 首页/设备 | feature/home |
| 成员 C | 消息/云服务 | feature/message |
| 成员 D | 设置/系统 | feature/settings |

---

## 🔀 代码合并流程

### 方式 1: Pull Request（推荐）

```
1. 成员推送 feature/xxx 分支到远程
2. 在 GitHub/GitLab 上创建 Pull Request
3. 你（负责人）Review 代码
4. 确认无误后合并到 main
5. 其他成员拉取更新
```

### 方式 2: 直接合并（小团队）

```bash
# 成员完成功能后通知你
# 你执行合并：

git checkout main
git pull origin main
git merge feature/login
git push origin main

# 通知其他成员拉取更新
```

---

## ⚠️ 避免冲突的规则

### 1. 目录隔离
```
modules/
├── me/              # 成员 A 专属
├── login/           # 成员 B 专属
├── home/            # 成员 C 专属
└── message/         # 成员 D 专属
```

**规则**：每人只修改自己的目录

### 2. 公共文件修改
```
framework/           # 需要修改时先沟通
conftest.py         # 修改前通知所有人
pytest.ini          # 修改前通知所有人
```

### 3. 提交前检查
```bash
# 提交前先做：
git pull origin main  # 拉取最新代码
git merge main        # 合并到当前分支
# 解决冲突（如果有）
git push origin feature/xxx
```

---

## 🆘 冲突解决

### 如果提示冲突：

```bash
# 1. 查看冲突文件
git status

# 2. 打开冲突文件，找到 <<<<<<< 标记
# 保留需要的代码，删除标记

# 3. 标记为已解决
git add .

# 4. 继续合并
git commit -m "merge: resolve conflict"
```

---

## 📊 项目进度追踪

### 在 GitHub/GitLab 上：

1. **Projects/Kanban** - 看板管理任务
2. **Issues** - 记录问题和需求
3. **Pull Requests** - 代码审查
4. **Insights** - 查看贡献统计

---

## 💡 最佳实践

1. **小步提交** - 完成一个小功能就提交
2. **写清楚 commit message** - 方便追溯
3. **及时拉取更新** - 每天至少一次
4. **完成功能就合并** - 不要长期留在分支上
5. **Review 后再合并** - 保证代码质量

---

## 📚 成员必备 Git 命令

```bash
# 克隆仓库
git clone <仓库地址>

# 创建并切换分支
git checkout -b feature/xxx

# 查看状态
git status

# 添加文件
git add .

# 提交
git commit -m "描述"

# 推送
git push origin feature/xxx

# 拉取更新
git pull origin main

# 合并分支
git merge main

# 查看历史
git log --oneline
```

---

*文档版本: v1.0*
