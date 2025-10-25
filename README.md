# AI Article Generator

A Django-based application that generates multiple articles from a single large DOCX document using OpenAI's GPT model.

## Features

- 📄 Upload DOCX files with 25,000+ words
- 🤖 Generate multiple unique articles using AI
- 📊 Customize number of articles and target word count
- 💾 Save articles to database
- 📋 Copy articles to clipboard with one click
- 🗑️ Delete individual or all articles
- 🎨 Modern, responsive UI

## Requirements

- Python 3.8+
- Django 5.2.7
- OpenAI API key

## Installation

1. **Clone or navigate to the project directory:**
   ```bash
   cd aritcle_generator
   ```

2. **Create and activate virtual environment (if not already done):**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up environment variables:**
   - Copy `.env.example` to `.env`
   - Add your OpenAI API key:
     ```
     OPENAI_API_KEY=your-actual-api-key-here
     ```

5. **Run migrations:**
   ```bash
   cd articlegenerator
   python manage.py makemigrations
   python manage.py migrate
   ```

6. **Create a superuser (optional, for admin access):**
   ```bash
   python manage.py createsuperuser
   ```

7. **Run the development server:**
   ```bash
   python manage.py runserver
   ```

8. **Access the application:**
   Open your browser and go to: `http://localhost:8000`

## Usage

1. **Upload a DOCX file** containing your source content (recommended 25,000+ words)
2. **Set parameters:**
   - Number of articles to generate (1-50)
   - Target word count per article (100-2000)
3. **Click "Generate Articles"** and wait for the AI to create your content
4. **View, copy, or delete** generated articles from the main page

## Important Notes

- Article generation respects OpenAI rate limits with a 1.3-second delay between requests
- Generating 20 articles will take approximately 30-45 seconds
- Articles are saved to the database and persist between sessions
- The AI uses GPT-3.5-turbo model for cost-effective generation

## Project Structure

```
aritcle_generator/
├── articlegenerator/           # Django project
│   ├── articlegenerator/       # Project settings
│   │   ├── settings.py
│   │   ├── urls.py
│   │   └── wsgi.py
│   ├── articles/               # Articles app
│   │   ├── models.py           # Article model
│   │   ├── views.py            # View logic
│   │   ├── urls.py             # URL patterns
│   │   └── templates/          # HTML templates
│   └── manage.py
├── venv/                       # Virtual environment
├── requirements.txt            # Python dependencies
├── .env.example                # Environment variables template
└── README.md                   # This file
```

## API Rate Limits

The application includes built-in rate limiting to respect OpenAI's API guidelines:
- 1.3 seconds delay between article generation requests
- Prevents API throttling and ensures stable operation

## Troubleshooting

**Issue: "Please upload a DOCX file" error**
- Ensure your file has a `.docx` extension
- Make sure the file is a valid Microsoft Word document

**Issue: Articles not generating**
- Check your OpenAI API key in the `.env` file
- Verify you have API credits available
- Check the terminal for error messages

**Issue: "The source document seems quite short" warning**
- This is just a warning; generation will continue
- For best results, use documents with 10,000+ words

## License

This project is open source and available for personal and commercial use.

## Support

For issues or questions, please check the Django and OpenAI documentation:
- [Django Documentation](https://docs.djangoproject.com/)
- [OpenAI API Documentation](https://platform.openai.com/docs/)

