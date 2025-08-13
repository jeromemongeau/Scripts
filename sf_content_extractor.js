// Text Content Extractor for Screaming Frog
// Version 1.0 - Optimisé pour extraction de contenu texte principal

try {
  // Fonction pour nettoyer le texte
  function cleanText(text) {
    if (!text) return '';
    return text
      .replace(/\s+/g, ' ') // Remplacer les espaces multiples
      .replace(/\n+/g, ' ') // Remplacer les retours à la ligne
      .trim();
  }
  
  // Fonction pour extraire le contenu principal en excluant menus/footers
  function extractMainContent() {
    let content = '';
    
    // 1. Contenu principal - cibler les zones de contenu spécifiques
    const mainSelectors = [
      'main',
      '[role="main"]',
      '.main-content',
      '.content',
      '.article-content',
      '.post-content',
      '.entry-content',
      '#content',
      '#main',
      '.container .row', // Bootstrap
      '.col-md-8', // Bootstrap content columns
      '.col-lg-8',
      '.col-md-9',
      '.col-lg-9'
    ];
    
    let mainElement = null;
    for (const selector of mainSelectors) {
      mainElement = document.querySelector(selector);
      if (mainElement) break;
    }
    
    // Si pas de main trouvé, utiliser body mais exclure les zones de navigation
    if (!mainElement) {
      mainElement = document.body;
    }
    
    // 2. Extraire le contenu en excluant les zones de navigation
    const excludeSelectors = [
      'nav',
      '.nav',
      '.navigation',
      '.menu',
      '.navbar',
      '.header',
      '.footer',
      'footer',
      '.sidebar',
      '.widget',
      '.advertisement',
      '.ads',
      '.social',
      '.social-media',
      '.breadcrumb',
      '.breadcrumbs',
      '.pagination',
      '.comments',
      '.related',
      '.recommended',
      '.newsletter',
      '.newsletter-signup',
      '.cookie-notice',
      '.cookie-banner',
      '.popup',
      '.modal',
      '[role="navigation"]',
      '[role="complementary"]',
      '[role="banner"]',
      '[role="contentinfo"]'
    ];
    
    // Créer une copie du DOM pour manipulation
    const tempDiv = document.createElement('div');
    tempDiv.innerHTML = mainElement.innerHTML;
    
    // Supprimer les éléments à exclure
    excludeSelectors.forEach(selector => {
      const elements = tempDiv.querySelectorAll(selector);
      elements.forEach(el => el.remove());
    });
    
    // 3. Extraire le texte des paragraphes et headings
    const textElements = tempDiv.querySelectorAll('p, h1, h2, h3, h4, h5, h6, li, blockquote, figcaption, .lead, .intro');
    
    textElements.forEach(element => {
      const text = cleanText(element.textContent);
      if (text && text.length > 10) { // Filtrer les textes trop courts
        const tagName = element.tagName.toLowerCase();
        
        // Formater selon le type d'élément
        if (tagName.startsWith('h')) {
          content += `\n${tagName.toUpperCase()}: ${text}\n`;
        } else if (tagName === 'li') {
          content += `- ${text}\n`;
        } else if (tagName === 'blockquote') {
          content += `"${text}"\n`;
        } else {
          content += `${text}\n`;
        }
      }
    });
    
    // 4. Extraire les listes importantes
    const lists = tempDiv.querySelectorAll('ul, ol');
    lists.forEach((list, index) => {
      if (index < 5) { // Limiter à 5 listes
        const items = Array.from(list.querySelectorAll('li'))
          .map(li => cleanText(li.textContent))
          .filter(text => text && text.length > 5);
        
        if (items.length > 0) {
          content += `\nLISTE ${index + 1}:\n`;
          items.forEach(item => {
            content += `- ${item}\n`;
          });
          content += '\n';
        }
      }
    });
    
    return content;
  }
  
  // 5. Fonction principale d'extraction
  const mainContent = extractMainContent();
  
  // 6. Formater le résultat final
  let result = mainContent;
  
  // Nettoyer le résultat final
  result = result.replace(/\n{3,}/g, '\n\n'); // Supprimer les lignes vides multiples
  
  // GARANTIR LE RETOUR
  return seoSpider.data(result);
  
} catch (error) {
  // En cas d'erreur, retourner au moins les informations de base
  const fallbackResult = `Erreur lors de l'extraction: ${error.toString()}
URL: ${window.location.href}
Titre: ${document.title || 'N/A'}
Description: ${document.querySelector('meta[name="description"]')?.getAttribute('content') || 'N/A'}`;
  
  return seoSpider.data(fallbackResult);
} 