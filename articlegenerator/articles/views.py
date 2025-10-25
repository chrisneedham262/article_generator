from django.shortcuts import render, redirect
from django.contrib import messages
from django.http import JsonResponse
from .models import Article
import docx
import os
from openai import OpenAI
from dotenv import load_dotenv, find_dotenv
import time

# Load environment variables from the correct path
load_dotenv(find_dotenv())

# Initialize OpenAI client
client = OpenAI(api_key=os.getenv('OPENAI_API_KEY'))

def read_docx(file):
    """
    Read content from a docx file
    """
    doc = docx.Document(file)
    full_text = []
    for paragraph in doc.paragraphs:
        if paragraph.text.strip():
            full_text.append(paragraph.text)
    return '\n'.join(full_text)

def generate_article_with_openai(source_content, target_word_count, article_number, total_articles):
    """
    Generate an article using OpenAI GPT with diverse content from different sections
    """
    try:
        # Split source content into chunks to get different perspectives
        words = source_content.split()
        total_words = len(words)
        chunk_size = min(8000, total_words // total_articles)
        
        # Get a different section for each article
        start_index = (article_number - 1) * chunk_size
        end_index = min(start_index + chunk_size + 2000, total_words)  # Overlap for context
        
        section_content = ' '.join(words[start_index:end_index])
        
        prompt = f"""You have been given a comprehensive book to read. Your task is to create article #{article_number} of {total_articles} unique articles that explore the MOST IMPORTANT and DISTINCT topics, concepts, or insights from this book.

CRITICAL REQUIREMENTS:
- Write EXACTLY {target_word_count} words (this is very important)
- Focus on a DIFFERENT key topic or concept than other articles in the series
- Article #{article_number} should cover unique insights from this section of the book
- Be highly engaging, informative, and provide deep analysis
- Include specific examples, details, and actionable insights
- DO NOT write generic summaries - dive deep into ONE specific important theme
- Create a compelling, specific title that reflects the unique angle

Book Section for Article #{article_number}:
{section_content[:12000]}

Format your response as:
TITLE: [Specific, compelling title for this unique article]

[Your {target_word_count}-word article exploring one major theme or insight from this section]

Remember: Write a full {target_word_count} words. This should be a complete, in-depth article, not a summary."""
        
        response = client.chat.completions.create(
            model="gpt-3.5-turbo-16k",
            messages=[
                {"role": "system", "content": "You are an expert content strategist and writer who creates comprehensive, insightful articles that explore deep themes and provide unique perspectives. You always write exactly the requested word count."},
                {"role": "user", "content": prompt}
            ],
            temperature=0.8,
            max_tokens=int(target_word_count * 2.5)  # Increased to ensure we get full length
        )
        
        generated_text = response.choices[0].message.content
        
        # Parse title and content
        if "TITLE:" in generated_text:
            parts = generated_text.split("\n", 2)
            title = parts[0].replace("TITLE:", "").strip()
            content = parts[2].strip() if len(parts) > 2 else parts[1].strip()
        else:
            title = f"Key Insights from the Book - Article #{article_number}"
            content = generated_text
        
        # Calculate word count
        word_count = len(content.split())
        
        return title, content, word_count
        
    except Exception as e:
        print(f"Error generating article: {str(e)}")
        return None, None, None

def index(request):
    """
    Main page - shows upload form and list of generated articles
    """
    articles = Article.objects.all()
    return render(request, 'articles/index.html', {'articles': articles})

def upload_and_generate(request):
    """
    Handle docx file upload and generate articles
    """
    if request.method == 'POST':
        docx_file = request.FILES.get('docx_file')
        num_articles = int(request.POST.get('num_articles', 20))
        target_word_count = int(request.POST.get('word_count', 500))
        
        if not docx_file:
            messages.error(request, 'Please upload a DOCX file.')
            return redirect('index')
        
        if not docx_file.name.endswith('.docx'):
            messages.error(request, 'Please upload a valid DOCX file.')
            return redirect('index')
        
        try:
            # Read the docx file
            source_content = read_docx(docx_file)
            
            if len(source_content.split()) < 1000:
                messages.warning(request, 'The source document seems quite short. Proceeding anyway...')
            
            # Generate articles
            generated_count = 0
            for i in range(num_articles):
                title, content, word_count = generate_article_with_openai(
                    source_content, 
                    target_word_count, 
                    i + 1,
                    num_articles
                )
                
                if title and content:
                    Article.objects.create(
                        title=title,
                        content=content,
                        word_count=word_count,
                        source_file=docx_file.name
                    )
                    generated_count += 1
                
                # Add delay to respect rate limits (1.3 seconds as per rules)
                if i < num_articles - 1:
                    time.sleep(1.3)
            
            messages.success(request, f'Successfully generated {generated_count} articles!')
            return redirect('index')
            
        except Exception as e:
            messages.error(request, f'Error processing file: {str(e)}')
            return redirect('index')
    
    return redirect('index')

def delete_article(request, article_id):
    """
    Delete a specific article
    """
    try:
        article = Article.objects.get(id=article_id)
        article.delete()
        messages.success(request, 'Article deleted successfully.')
    except Article.DoesNotExist:
        messages.error(request, 'Article not found.')
    
    return redirect('index')

def clear_all_articles(request):
    """
    Clear all articles from the database
    """
    if request.method == 'POST':
        count = Article.objects.count()
        Article.objects.all().delete()
        messages.success(request, f'Deleted {count} articles.')
    
    return redirect('index')
