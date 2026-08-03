from flask import Blueprint, render_template, request, redirect, url_for, session, current_app
from flask_babel import gettext as _, get_locale
import os
import shutil

bp = Blueprint('main', __name__)

CV_PDF_FILENAMES = {
    'zh': 'CV-JinhaoZhao-Aug2026-zh.pdf',
    'en': 'CV-JinhaoZhao-Aug2026-en.pdf',
}

RESUME_PDF_FILENAMES = {
    'zh': 'Resume-JinhaoZhao-zh.pdf',
    'en': 'Resume-JinhaoZhao-en.pdf',
}


@bp.route('/')
def index():
    zh_cv_url, en_cv_url = _pdf_urls('cv', CV_PDF_FILENAMES)
    zh_resume_url, en_resume_url = _pdf_urls('resume', RESUME_PDF_FILENAMES)
    profile_image_url = _profile_image_url()
    locale = str(get_locale())
    return render_template(
        'index.html',
        zh_cv_url=zh_cv_url,
        en_cv_url=en_cv_url,
        zh_resume_url=zh_resume_url,
        en_resume_url=en_resume_url,
        profile_image_url=profile_image_url,
        locale=locale,
    )


def _pdf_urls(directory, filenames):
    static_dir = os.path.join(current_app.root_path, 'static', directory)
    zh_pdf_name = filenames['zh']
    en_pdf_name = filenames['en']
    zh_pdf_fs = os.path.join(static_dir, zh_pdf_name)
    en_pdf_fs = os.path.join(static_dir, en_pdf_name)
    zh_pdf_url = url_for('static', filename=f'{directory}/{zh_pdf_name}') if os.path.exists(zh_pdf_fs) else None
    en_pdf_url = url_for('static', filename=f'{directory}/{en_pdf_name}') if os.path.exists(en_pdf_fs) else None
    return zh_pdf_url, en_pdf_url


def _profile_image_url():
    root_dir = os.path.dirname(current_app.root_path)
    static_img_dir = os.path.join(current_app.root_path, 'static', 'img')
    os.makedirs(static_img_dir, exist_ok=True)

    exts = ('.jpg', '.jpeg', '.png', '.webp', '.gif')
    prefer = ('profile', 'avatar', 'headshot', 'portrait')

    # Check existing static images first
    try:
        for name in sorted(os.listdir(static_img_dir)):
            if name.lower().endswith(exts):
                return url_for('static', filename=f'img/{name}')
    except Exception:
        pass

    # Otherwise, look in workspace root for a likely image
    candidates = []
    try:
        for name in sorted(os.listdir(root_dir)):
            if name.lower().endswith(exts):
                candidates.append(name)
    except Exception:
        pass

    # Prefer well-known names
    for base in prefer:
        for name in candidates:
            if os.path.splitext(name)[0].lower().startswith(base):
                src = os.path.join(root_dir, name)
                dst = os.path.join(static_img_dir, name)
                try:
                    shutil.copy2(src, dst)
                    return url_for('static', filename=f'img/{name}')
                except Exception:
                    pass

    # Fallback: first found image
    if candidates:
        name = candidates[0]
        src = os.path.join(root_dir, name)
        dst = os.path.join(static_img_dir, name)
        try:
            shutil.copy2(src, dst)
            return url_for('static', filename=f'img/{name}')
        except Exception:
            return None
    return None


@bp.route('/publications')
def publications():
    return render_template('publications.html')


@bp.route('/projects')
def projects():
    return render_template('projects.html')


# Teaching page removed


@bp.route('/contact')
def contact():
    return render_template('contact.html')


@bp.route('/set-language/<lang_code>')
def set_language(lang_code):
    languages = current_app.config.get('LANGUAGES', {})
    if lang_code in languages:
        session['lang'] = lang_code
    return redirect(request.referrer or url_for('main.index'))
