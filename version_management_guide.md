# 🔢 Version Management and Deployment Guide

This document explains how to manage your code, Docker image, and Git tags versions in a **consistent and simple** way using `bump2version`.

---

## 📁 Project Structure

```
myapp/
│
├─ analyze.py
├─ version.txt
├─ requirements.txt
├─ Dockerfile
└─ .bumpversion.cfg
```

---

## 🧩 Role of Each File

| File | Purpose |
|------|----------|
| `analyze.py` | Main Python entry point that reads the app version from `version.txt`. |
| `version.txt` | **Single source of truth** for the project version. |
| `.bumpversion.cfg` | Configuration file for `bump2version` that automates version bumping, Git commit, and tagging. 

---

## 🧠 How Versioning Works

- The current version is stored in `version.txt`.
- The `bump2version` tool automatically updates this file and creates a new Git commit and tag.
- Python reads the version at runtime from `version.txt`.
- The Docker image is built and tagged with the same version.

---

## ⚙️ Installation

Install `bump2version`:

```bash
pip install bump2version
```

---

## 🚀 Usage

### Step 1 — Check Current Version
View your current version number:

```bash
# Works on both Windows and Linux
cat version.txt
```

Or in PowerShell:

```powershell
Get-Content version.txt
```

---

### Step 2 — Bump the Version

Run one of the following commands depending on what you want to bump:

```bash
bump2version patch  # 1.0.0 → 1.0.1
bump2version minor  # 1.0.0 → 1.1.0
bump2version major  # 1.0.0 → 2.0.0
```

This automatically:
- Updates `version.txt`
- Commits the change
- Creates a Git tag (`v1.0.1`, for example)

---

### Step 3 — Push Changes to Git

After bumping the version, push both commits and tags:

```bash
git push
git push --tags
```

---

### Step 4 — Build the Docker Image
Replace `SOURCE_IMAGE` by your custom image name in any of the following commands. For example, you can use your model name (no space allowed).

**Windows PowerShell:**
```powershell
docker build . -t SOURCE_IMAGE:$(Get-Content version.txt) --build-arg VERSION=$(Get-Content version.txt)
```

**Linux / macOS:**
```bash
docker build . -t SOURCE_IMAGE:$(cat version.txt) --build-arg VERSION=$(cat version.txt)
```

This builds the image using the same version tag as in your Python and Git.

---

### Step 5 — Run the Docker Container

**Windows PowerShell:**
```powershell
docker run --rm SOURCE_IMAGE:$(Get-Content version.txt)
```

**Linux / macOS:**
```bash
docker run --rm SOURCE_IMAGE:$(cat version.txt)
```

---

### Step 6 — Push Docker Image to Qarnot Registry

**Windows PowerShell:**
```powershell
docker login --username support@biophonia.fr containers.qarnot.co
docker tag SOURCE_IMAGE:$(Get-Content version.txt) containers.qarnot.com/supporbiopho/SOURCE_IMAGE:$(Get-Content version.txt)
docker push containers.qarnot.com/supporbiopho/SOURCE_IMAGE:$(Get-Content version.txt)
```

**Linux / macOS:**
```bash
docker login --username support@biophonia.fr containers.qarnot.co
docker tag SOURCE_IMAGE:$(cat version.txt) containers.qarnot.com/supporbiopho/SOURCE_IMAGE:$(cat version.txt)
docker push containers.qarnot.com/supporbiopho/SOURCE_IMAGE:$(cat version.txt)
```

---

## ✅ Summary

| Step | Action | Tool |
|------|--------|------|
| 1 | Edit or bump version | `bump2version` |
| 2 | Commit and tag | `bump2version` (automatic) |
| 3 | Build image | `docker build` |
| 4 | Push image | `docker push` |

All components — your Python app, Docker image, and Git repository — stay **perfectly in sync**.

---


