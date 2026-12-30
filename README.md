# Downtown Los Angeles in 3D

Fly around a stylized 3D model of downtown Los Angeles in any web browser, on a phone or a computer.

- Landmarks, freeways with moving traffic, Koreatown, the Hollywood Sign and the mountains
- Midday, golden hour and night
- A Share button for sending the link by email or text message

There is no sign-in and nothing to install.

## Publish it on Streamlit Community Cloud

1. Put this folder in a public GitHub repository.
2. Open https://share.streamlit.io and sign in with GitHub.
3. Click **Create app**, then choose to deploy a public app from GitHub.
4. Choose the repository, branch `main` and main file `streamlit_app.py`.
5. In **App URL**, type a short name, such as `downtown-la-3d`.
6. Click **Deploy** and wait a few minutes.

When a change is pushed to GitHub, the website updates by itself.

## Send it to someone

Open the website, click **Share**, then choose **Email**, **Text message** or **Copy link**.

If nobody has visited for a while, Streamlit puts the website to sleep. The next visitor clicks a button to wake it up and waits about a minute.

## Files

| File | What it is |
| --- | --- |
| `streamlit_app.py` | The main file for Streamlit |
| `city.html` | The whole 3D city |
| `share.html` | The Share button |
| `requirements.txt` | What Streamlit must install |
| `.streamlit/config.toml` | Page settings |
| `test_app.py` | Automatic checks. Run them with `python -m unittest` |

## Run it on your own computer

```bash
pip install -r requirements.txt
```

```bash
streamlit run streamlit_app.py
```

## Good to know

The model is stylized, not a survey. Some colors, signs, shops and positions are invented or approximate. It is a personal project, not connected to the places or brands it shows.

The page loads Three.js r128 and OrbitControls (three.js authors, MIT License) from public libraries on the internet.
