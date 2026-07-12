(function() {
    'use strict';

    // Конфигурация тем
    const THEMES = {
        'default': {
            name: 'Светлая (Bootstrap)',
            css: '/static/css/themes/default.css'
        },
        'dark': {
            name: 'Тёмная',
            css: '/static/css/themes/dark.css'
        },
        'material-light': {
            name: 'Material Light',
            css: '/static/css/themes/material-light.css'
        },
        'material-dark': {
            name: 'Material Dark',
            css: '/static/css/themes/material-dark.css'
        },
        'nord': {
            name: 'Nord',
            css: '/static/css/themes/nord.css'
        },
        'dracula': {
            name: 'Dracula',
            css: '/static/css/themes/dracula.css'
        }
    };

    // Получение текущей темы из кук
    function getCurrentTheme() {
        const cookies = document.cookie.split(';');
        for (let cookie of cookies) {
            const [name, value] = cookie.trim().split('=');
            if (name === 'theme') {
                return value || 'default';
            }
        }
        return 'default';
    }

    // Сохранение темы в куки (на 30 дней)
    function setThemeCookie(theme) {
        const expires = new Date();
        expires.setTime(expires.getTime() + (30 * 24 * 60 * 60 * 1000));
        document.cookie = `theme=${theme}; expires=${expires.toUTCString()}; path=/`;
    }

    // Создание и загрузка CSS для темы
    function loadTheme(themeKey) {
        // Удаляем старый link, если есть
        const oldLink = document.getElementById('theme-stylesheet');
        if (oldLink) {
            oldLink.remove();
        }

        // Получаем URL CSS файла
        const theme = THEMES[themeKey];
        if (!theme) {
            console.warn('Theme not found:', themeKey);
            return;
        }

        // Создаем новый link
        const link = document.createElement('link');
        link.id = 'theme-stylesheet';
        link.rel = 'stylesheet';
        link.href = theme.css;
        link.type = 'text/css';

        // Добавляем в head перед bootstrap, но после theme-switcher.css
        const head = document.head;
        const bootstrapLink = head.querySelector('link[href*="bootstrap"]');
        if (bootstrapLink) {
            head.insertBefore(link, bootstrapLink);
        } else {
            head.appendChild(link);
        }

        // Обновляем куки
        setThemeCookie(themeKey);

        // Обновляем состояние переключателей
        updateSwitcherUI(themeKey);
    }

    // Обновление UI переключателей
    function updateSwitcherUI(themeKey) {
        // Обновляем select, если существует
        const select = document.getElementById('theme-select');
        if (select) {
            select.value = themeKey;
        }

        // Обновляем toggle switch, если существует
        const switcher = document.getElementById('theme-switcher');
        if (switcher) {
            const isDark = ['dark', 'material-dark', 'dracula'].includes(themeKey);
            if (isDark) {
                switcher.classList.add('active');
            } else {
                switcher.classList.remove('active');
            }
        }
    }

    // Создание UI переключателя
    function createThemeSwitcher() {
        const wrapper = document.createElement('div');
        wrapper.className = 'theme-switcher-wrapper';
        wrapper.innerHTML = `
            <div class="theme-switcher" id="theme-switcher" role="button" aria-label="Переключить тему">
                <div class="slider"></div>
            </div>
            <select class="theme-select" id="theme-select">
                ${Object.entries(THEMES).map(([key, value]) => 
                    `<option value="${key}">${value.name}</option>`
                ).join('')}
            </select>
        `;

        // Добавляем обработчики
        const switcher = wrapper.querySelector('#theme-switcher');
        const select = wrapper.querySelector('#theme-select');

        // Обработчик для toggle switch
        switcher.addEventListener('click', function() {
            const current = getCurrentTheme();
            // Если текущая тёмная, переключаем на светлую, иначе на тёмную
            const isDark = ['dark', 'material-dark', 'dracula'].includes(current);
            const newTheme = isDark ? 'default' : 'dark';
            loadTheme(newTheme);
        });

        // Обработчик для select
        select.addEventListener('change', function() {
            loadTheme(this.value);
        });

        return wrapper;
    }

    // Инициализация
    document.addEventListener('DOMContentLoaded', function() {
        // Добавляем переключатель в навигацию
        const navContainer = document.querySelector('.navbar .container');
        const navCollapse = navContainer.querySelector('.collapse.navbar-collapse');
        
        if (navCollapse) {
            const ul = navCollapse.querySelector('ul.navbar-nav');
            if (ul) {
                const li = document.createElement('li');
                li.className = 'nav-item';
                li.style.display = 'flex';
                li.style.alignItems = 'center';
                li.appendChild(createThemeSwitcher());
                ul.appendChild(li);
            }
        }

        // Загружаем сохраненную тему
        const savedTheme = getCurrentTheme();
        if (savedTheme && THEMES[savedTheme]) {
            loadTheme(savedTheme);
        } else {
            loadTheme('default');
        }
    });

})();