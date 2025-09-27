"""
Сервис для извлечения контента из веб-страниц.
"""

import logging
import requests
from bs4 import BeautifulSoup
from typing import Optional, Dict, Any

from src.config.config_loader import ConfigLoader
from src.services.exceptions import WebExtractorServiceError

# Настройка логирования
logger = logging.getLogger(__name__)


class WebExtractorService:
    """Класс для извлечения контента из веб-страниц."""

    def __init__(self, config_loader: Optional[ConfigLoader] = None):
        """
        Инициализация сервиса извлечения веб-контента.
        
        Args:
            config_loader: Загрузчик конфигурации (опционально)
        """
        self.config_loader = config_loader or ConfigLoader()
        self.timeout = self.config_loader.get_setting('web_extractor.timeout', 30)
        self.max_content_length = self.config_loader.get_setting('web_extractor.max_content_length', 10485760)  # 10MB по умолчанию
        self.user_agent = self.config_loader.get_setting('web_extractor.user_agent', 'TelegramBotAssistant/1.0')
        
        logger.info("Инициализирован WebExtractorService")

    def extract_content(self, url: str) -> Dict[str, Any]:
        """
        Извлечение контента из веб-страницы.
        
        Args:
            url: URL веб-страницы для извлечения контента
            
        Returns:
            Словарь с извлеченным контентом
            
        Raises:
            WebExtractorServiceError: При ошибках извлечения контента
        """
        try:
            logger.info(f"Извлечение контента из {url}")
            
            # Заголовки для запроса
            headers = {
                'User-Agent': self.user_agent
            }
            
            # Выполнение HTTP-запроса
            response = requests.get(url, headers=headers, timeout=self.timeout)
            response.raise_for_status()
            
            # Проверка размера контента
            if len(response.content) > self.max_content_length:
                raise WebExtractorServiceError(
                    f"Размер контента превышает максимальный допустимый ({self.max_content_length} байт)"
                )
            
            # Парсинг HTML
            soup = BeautifulSoup(response.content, 'html.parser')
            
            # Извлечение основного текста
            text_content = self._extract_text(soup)
            
            # Извлечение заголовка
            title = self._extract_title(soup)
            
            # Извлечение мета-описания
            description = self._extract_description(soup)
            
            # Извлечение изображений
            images = self._extract_images(soup, url)
            
            result = {
                'url': url,
                'title': title,
                'description': description,
                'text_content': text_content,
                'images': images,
                'content_length': len(response.content)
            }
            
            logger.info(f"Контент успешно извлечен из {url}")
            return result
        except requests.exceptions.RequestException as e:
            logger.error(f"Ошибка при выполнении HTTP-запроса к {url}: {str(e)}")
            raise WebExtractorServiceError(f"Ошибка при выполнении HTTP-запроса: {str(e)}", e)
        except WebExtractorServiceError:
            # Перевыброс пользовательского исключения
            raise
        except Exception as e:
            logger.error(f"Ошибка при извлечении контента из {url}: {str(e)}")
            raise WebExtractorServiceError(f"Ошибка при извлечении контента: {str(e)}", e)

    def _extract_text(self, soup: BeautifulSoup) -> str:
        """
        Извлечение основного текстового контента из HTML.
        
        Args:
            soup: Объект BeautifulSoup с разобранным HTML
            
        Returns:
            Основной текстовый контент страницы
        """
        # Удаление скриптов и стилей
        for script in soup(["script", "style"]):
            script.decompose()
            
        # Попытка найти основной контент в типичных тегах
        content_selectors = [
            'article',
            '[role="main"]',
            'main',
            '.content',
            '#content',
            '.post',
            '.article-content'
        ]
        
        text_content = ""
        for selector in content_selectors:
            content = soup.select_one(selector)
            if content:
                text_content = content.get_text(separator=' ', strip=True)
                break
        
        # Если не найдено, используем текст всего документа
        if not text_content:
            text_content = soup.get_text(separator=' ', strip=True)
            
        # Очистка текста от лишних пробелов
        lines = (line.strip() for line in text_content.splitlines())
        chunks = (phrase.strip() for line in lines for phrase in line.split("  "))
        text_content = ' '.join(chunk for chunk in chunks if chunk)
        
        return text_content

    def _extract_title(self, soup: BeautifulSoup) -> str:
        """
        Извлечение заголовка страницы.
        
        Args:
            soup: Объект BeautifulSoup с разобранным HTML
            
        Returns:
            Заголовок страницы
        """
        title_tag = soup.find('title')
        if title_tag:
            return title_tag.get_text(strip=True)
        
        # Попытка найти заголовок в h1
        h1_tag = soup.find('h1')
        if h1_tag:
            return h1_tag.get_text(strip=True)
            
        return "Без заголовка"

    def _extract_description(self, soup: BeautifulSoup) -> str:
        """
        Извлечение мета-описания страницы.
        
        Args:
            soup: Объект BeautifulSoup с разобранным HTML
            
        Returns:
            Мета-описание страницы
        """
        description_tag = soup.find('meta', attrs={'name': 'description'})
        if description_tag and description_tag.get('content'):
            return description_tag['content'].strip()
            
        # Попытка найти Open Graph описание
        og_description_tag = soup.find('meta', attrs={'property': 'og:description'})
        if og_description_tag and og_description_tag.get('content'):
            return og_description_tag['content'].strip()
            
        return ""

    def _extract_images(self, soup: BeautifulSoup, base_url: str) -> list:
        """
        Извлечение URL изображений со страницы.
        
        Args:
            soup: Объект BeautifulSoup с разобранным HTML
            base_url: Базовый URL страницы для формирования абсолютных путей
            
        Returns:
            Список URL изображений
        """
        images = []
        img_tags = soup.find_all('img', src=True)
        
        for img in img_tags:
            src = img['src']
            # Преобразование относительных URL в абсолютные
            if src.startswith('//'):
                src = 'https:' + src
            elif src.startswith('/'):
                src = base_url.rstrip('/') + src
            elif not src.startswith(('http://', 'https://')):
                src = base_url.rstrip('/') + '/' + src
                
            images.append({
                'url': src,
                'alt': img.get('alt', '').strip() if img.get('alt') else ''
            })
            
        return images

    def clean_and_format_text(self, text: str) -> str:
        """
        Очистка и форматирование текстового контента.
        
        Args:
            text: Исходный текст для очистки и форматирования
            
        Returns:
            Очищенный и отформатированный текст
        """
        try:
            logger.debug("Очистка и форматирование текста")
            
            # Удаление лишних пробелов и пустых строк
            lines = (line.strip() for line in text.splitlines())
            chunks = (phrase.strip() for line in lines for phrase in line.split("  "))
            cleaned_text = ' '.join(chunk for chunk in chunks if chunk)
            
            logger.debug("Текст успешно очищен и отформатирован")
            return cleaned_text
        except Exception as e:
            logger.error(f"Ошибка при очистке и форматировании текста: {str(e)}")
            raise WebExtractorServiceError(f"Ошибка при очистке и форматировании текста: {str(e)}", e)