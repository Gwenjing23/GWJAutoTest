# WorkBuddy 团队共享方案

> 团队成员都使用 WorkBuddy，框架直接共享，无需打包

---

## 🎯 核心思路

既然都用 WorkBuddy，**框架代码本身就是共享的**，只需要：
1. 告诉成员项目路径
2. 提供快速上手指南
3. 分配任务和分支

---

## 📂 项目位置

```
主项目路径: c:\Users\zhang\WorkBuddy\20260325153437\app-automation\
```

**成员操作**：在 WorkBuddy 中打开此目录即可

---

## 👥 成员接入步骤（2 分钟）

### 成员端操作

1. **打开 WorkBuddy**

2. **切换到这个项目目录**：
   ```
   c:\Users\zhang\WorkBuddy\20260325153437\app-automation\
   ```
   
   或者通过 WorkBuddy 的文件浏览器打开

3. **运行环境检查**：
   ```bash
   scripts\check_env.bat
   ```

4. **开始开发** - 直接编辑文件，WorkBuddy 自动保存

---

## 🔄 协作模式

### 方式 1: Git 协作（推荐）

```bash
# 成员在 WorkBuddy 终端执行：

# 1. 创建自己的分支
git checkout -b feature/xxx

# 2. 复制模板开始开发
cp -r modules/template modules/xxx

# 3. 编写用例...

# 4. 提交（代码自动同步到共享目录）
git add .
git commit -m "feat: xxx module"
git push origin feature/xxx
```

### 方式 2: 直接共享（小团队）

如果团队小、不冲突，可以直接在共享目录开发：

```
app-automation/
├── modules/
│   ├── me/           # 成员 A 负责
│   ├── login/        # 成员 B 负责
│   ├── home/         # 成员 C 负责
│   └── message/      # 成员 D 负责
```

**规则**：
- 每人只改自己的模块目录
- 不要同时修改 framework/ 目录
- 修改前在群里说一声

---

## 📋 给成员的快速指南

### 成员收到后只需做 3 件事：

1. **确认环境**
   ```bash
   # 在 WorkBuddy 终端运行
   python --version
   appium --version
   adb devices
   ```

2. **安装依赖（首次）**
   ```bash
   pip install -r requirements.txt
   ```

3. **运行示例测试**
   ```bash
   # 启动 Appium（终端 1）
   appium
   
   # 运行测试（终端 2）
   pytest modules/me/test_me.py -v
   ```

---

## 🚀 任务分配模板

发给成员的消息模板：

```
📋 你的自动化任务

项目路径: c:\Users\zhang\WorkBuddy\20260325153437\app-automation\

负责模块: 【登录模块】
分支名: feature/login

快速开始:
1. 在 WorkBuddy 中打开项目路径
2. 运行: git checkout -b feature/login
3. 复制模板: cp -r modules/template modules/login
4. 参考 docs/03-编写用例规范.md 开始编写
5. 运行测试: pytest modules/login/ -v

有问题看 docs/04-常见问题.md 或问我
```

---

## 💡 优势

| 传统方式 | WorkBuddy 共享 |
|---------|---------------|
| 打包分发代码 | 直接共享目录 |
| 各自配置环境 | 环境已配好 |
| 版本可能不一致 | 始终同步 |
| 需要 Git 仓库 | 可选 Git |

---

## ⚠️ 注意事项

1. **不要删除 framework/ 目录** - 这是公共代码
2. **修改前先 pull** - 避免覆盖他人代码
3. **及时 commit** - 保留修改历史
4. **大改动先沟通** - 避免冲突

---

## 📚 成员必读文档

按顺序阅读：
1. `README.md` - 项目简介
2. `docs/02-快速开始.md` - 5 分钟上手
3. `docs/03-编写用例规范.md` - 编码规范
4. `modules/template/` - 复制模板开始

---

*更新日期: 2026-03-30*
