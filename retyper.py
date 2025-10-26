import base64
import google.generativeai as genai
from pathlib import Path
import os
import logging
import tkinter as tk
from tkinter import filedialog, messagebox, font
from datetime import datetime
from typing import Optional
import math

# Set up logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

class PDFAnalyzer:
    def __init__(self, api_key: str):
        """Initialize the PDFAnalyzer with Gemini API key."""
        self.api_key = api_key
        genai.configure(api_key=self.api_key)
        self.model = genai.GenerativeModel("gemini-2.5-flash")

    def analyze_pdf(self, pdf_path: Path, prompt: str) -> Optional[str]:
        """Analyze PDF directly with Gemini."""
        try:
            # Read and encode the local file
            with open(pdf_path, "rb") as doc_file:
                doc_data = base64.standard_b64encode(doc_file.read()).decode("utf-8")

            response = self.model.generate_content([{'mime_type': 'application/pdf', 'data': doc_data}, prompt])
            return response.text
        except Exception as e:
            logger.error(f"Error analyzing PDF: {e}")
            return None

    def save_markdown_results(self, markdown_content: str, output_file: Path) -> None:
        """Save markdown content to file with error handling."""
        try:
            with output_file.open("w", encoding="utf-8") as f:
                f.write(markdown_content)
            logger.info(f"Analysis results saved to {output_file}")
        except Exception as e:
            logger.error(f"Error saving markdown file: {e}")

    def restructure_markdown(self, markdown_content: str, output_file: Path, prompt: str = """
                             
    retype a new version of this as to be more readable with more structured and white spaces

    """) -> Optional[str]:
        """Restructure markdown content with Gemini with error handling."""
        try:
             response = self.model.generate_content([markdown_content, prompt])
             
             # Remove any "Slide X" references that might have been captured
             restructured_content = response.text.strip()

             if restructured_content:
                 self.save_markdown_results(restructured_content, output_file)
                 logger.info(f"Successfully restructured markdown content and saved to: {output_file}")
                 return restructured_content
             else:
                logger.error("No restructured content returned from gemini")
                return None
        except Exception as e:
            logger.error(f"Error in markdown restructuring: {e}")
            return None

    def simplify_markdown(self, markdown_content: str, output_file: Path, prompt: str = """
                         
    write a new simply explained sequential lecture while not summarize parts, with $ symbols for inline equations and $$ symbols for block/display equations , with more structured and white spaces
                                          
    """) -> Optional[str]:
        """Simplify markdown content with Gemini, with error handling."""
        try:
            response = self.model.generate_content([markdown_content, prompt])

             # Remove any "Slide X" references that might have been captured
            simplified_content = response.text.strip()

            if simplified_content:
                self.save_markdown_results(simplified_content, output_file)
                logger.info(f"Successfully simplified markdown content and saved to: {output_file}")
                return simplified_content
            else:
                logger.error("No simplified content returned from Gemini.")
                return None
        except Exception as e:
            logger.error(f"Error in markdown simplification: {e}")
            return None


class App:
    def __init__(self, master):
        self.master = master
        master.title("EXPLAINO")
        
        # Discord-like theme colors
        self.bg_color = "#36393f"
        self.fg_color = "#ffffff"
        self.accent_color = "#7289da"
        self.button_bg = "#424549"
        self.button_hover_bg = "#595c63"
        
        master.configure(bg=self.bg_color)

        # Font
        self.font = font.Font(family="Arial", size=10)

        # --- Main Frame ---
        main_frame = tk.Frame(master, bg=self.bg_color)
        main_frame.pack(padx=20, pady=20, fill=tk.BOTH, expand=True)

        # --- Header Frame ---
        header_frame = tk.Frame(main_frame, bg=self.bg_color)
        header_frame.pack(fill=tk.X, padx=10, pady=(10, 0))
        
        tk.Label(header_frame, text="Explaino", font=font.Font(family="Arial", size=16, weight='bold'), bg=self.bg_color, fg=self.fg_color).pack(side=tk.LEFT, anchor="w")
        tk.Label(header_frame, text="ابويا قالي كلمه زمان عمري ما انساها قالي يا عادل يبني", font=self.font, bg=self.bg_color, fg="#a0a0a0").pack(side=tk.LEFT, anchor="w", padx=(10,0))

        # --- Main Card Frame ---
        card_frame = tk.Frame(main_frame, bg="#282b30", bd=1, relief=tk.SOLID)  # Dark gray background
        card_frame.pack(fill=tk.BOTH, padx=10, pady=10, expand=True)
        
        # --- API Key Input ---
        api_key_frame = tk.Frame(card_frame, bg="#282b30")
        api_key_frame.pack(fill=tk.X, padx=10, pady=10)
        tk.Label(api_key_frame, text="Gemini API Key", font=self.font, bg="#282b30", fg=self.fg_color).pack(anchor="w", pady=(0, 2))
        self.api_key_entry = tk.Entry(api_key_frame, width=50, bg="#202225", fg=self.fg_color, insertbackground=self.fg_color, font=self.font, show='*')
        self.api_key_entry.pack(fill=tk.X)
        
        # --- File Selection ---
        file_select_frame = tk.Frame(card_frame, bg="#282b30")
        file_select_frame.pack(fill=tk.X, padx=10, pady=10)
        self.file_select_border = tk.Frame(file_select_frame, bg="#353a41", bd=2)
        self.file_select_border.pack(fill=tk.BOTH, expand=True, pady=0, padx=0)
        
        self.create_dashed_border(self.file_select_border, "#353a41", 2, 1, 5) # Use the method to draw dashed border
       
        file_select_inner = tk.Frame(self.file_select_border, bg="#282b30")
        file_select_inner.pack(fill=tk.BOTH, expand=True, padx=10, pady=20)

        # Upload Icon
        upload_icon = tk.Label(file_select_inner, text="⬆", font=font.Font(size=30), fg="#a0a0a0", bg="#282b30")
        upload_icon.pack(pady=5, expand=True)
        
        self.file_select_button = tk.Button(file_select_inner, text="Choose PDF file", font=self.font, fg="#5b6eae", bg="#282b30", command=self.browse_pdf, bd=0, activebackground="#282b30", relief=tk.FLAT)
        self.file_select_button.pack(pady=2)

        tk.Label(file_select_inner, text="or drag and drop", font=self.font, fg="#a0a0a0", bg="#282b30").pack(pady=0)

        self.pdf_path_label = tk.Label(file_select_inner, text="", font=self.font, fg="#a0a0a0", bg="#282b30")
        self.pdf_path_label.pack(pady=10)

        # --- Output Directory ---
        output_dir_frame = tk.Frame(card_frame, bg="#282b30")
        output_dir_frame.pack(fill=tk.X, padx=10, pady=10)
        tk.Label(output_dir_frame, text="Output Directory", font=self.font, bg="#282b30", fg=self.fg_color).pack(anchor="w", pady=(0, 2))
        
        output_dir_inner = tk.Frame(output_dir_frame, bg="#282b30")
        output_dir_inner.pack(fill=tk.X)

        self.output_dir_entry = tk.Entry(output_dir_inner, bg="#202225", fg="#a0a0a0", font=self.font, width=40, state='readonly')
        self.output_dir_entry.insert(0, "Default Directory")
        self.output_dir_entry.pack(side=tk.LEFT, expand=True, fill=tk.X)
       
        tk.Button(output_dir_inner, text="Browse", font=self.font, command=self.browse_output_dir, bg="#3a3f44", fg=self.fg_color, activebackground="#50555d", relief=tk.FLAT, bd=0, highlightthickness=0).pack(side=tk.LEFT, padx=(5, 0))

        # --- Action Buttons ---
        button_frame = tk.Frame(card_frame, bg="#282b30")
        button_frame.pack(fill=tk.X, padx=10, pady=10)

        self.start_button = tk.Button(button_frame, text="Start Analysis", command=self.start_analysis, bg=self.accent_color, fg=self.fg_color, font=self.font,
                            activebackground="#5b6eae", relief=tk.FLAT, bd=0, highlightthickness=0)
        self.start_button.pack(side=tk.LEFT, padx=5, pady=10, fill=tk.X, expand=True)
        
        self.restructure_button = tk.Button(button_frame, text="Restructure", command=self.restructure_markdown, state="disabled", bg=self.button_bg, fg=self.fg_color, font=self.font,
                                 activebackground=self.button_hover_bg, relief=tk.FLAT, bd=0, highlightthickness=0)
        self.restructure_button.pack(side=tk.LEFT, padx=5, pady=10, fill=tk.X, expand=True)
    
        self.simplify_button = tk.Button(button_frame, text="Simplify", command=self.simplify_markdown, state="disabled", bg=self.button_bg, fg=self.fg_color, font=self.font,
                                  activebackground=self.button_hover_bg, relief=tk.FLAT, bd=0, highlightthickness=0)
        self.simplify_button.pack(side=tk.LEFT, padx=5, pady=10, fill=tk.X, expand=True)
        
        # --- Status Bar ---
        status_frame = tk.Frame(main_frame, bg="#282b30")
        status_frame.pack(fill=tk.X, padx=10, pady=(0,10))

        self.status_label = tk.Label(status_frame, text="Ready to process PDF files. Select a file to begin.", font=self.font, bg="#282b30", fg="#a0a0a0", bd=1, relief=tk.SOLID)
        self.status_label.pack(fill=tk.X)


        self.pdf_path = None
        self.output_dir = Path(os.path.expanduser("~")) / "pdf_analyzer_output"
        self.markdown_content = None
        self.output_file = None
    
    def create_dashed_border(self, parent, color, border_width, dash_length, dash_space):
        """Simulates a dashed border using small frames"""
        
        parent_width = parent.winfo_reqwidth() # Get the parent frame width
        parent_height = parent.winfo_reqheight() # Get the parent frame height

        # Calculate number of dashes needed based on the perimeter of parent frame 
        perimeter = 2 * (parent_width + parent_height)
        num_dashes = int(perimeter / (dash_length + dash_space))

        for i in range(num_dashes):
            angle_rad = (i / num_dashes) * 2 * 3.14159 #Angle to calculate the position in circle
            x = parent_width/2 + (parent_width/2-10)*math.cos(angle_rad)
            y = parent_height/2 + (parent_height/2-10)*math.sin(angle_rad)
            
            dash = tk.Frame(parent, bg=color, width=dash_length, height=border_width)
            dash.place(x=x-dash_length/2, y=y-border_width/2)  

    def browse_pdf(self):
        filename = filedialog.askopenfilename(filetypes=[("PDF files", "*.pdf")])
        if filename:
            self.pdf_path = Path(filename)
            self.pdf_path_label.config(text=str(self.pdf_path.name))
            self.file_select_border.config(bg="#5b6eae") # Highlight the border on selection
            self.create_dashed_border(self.file_select_border, "#5b6eae", 2, 1, 5) # Update the dash border color on selection
            self.update_status("File selected!")
        
    def browse_output_dir(self):
         directory = filedialog.askdirectory()
         if directory:
            self.output_dir = Path(directory)
            self.output_dir_entry.config(state='normal')
            self.output_dir_entry.delete(0, tk.END)
            self.output_dir_entry.insert(0, str(self.output_dir))
            self.output_dir_entry.config(state='readonly')
            self.update_status("Output directory selected!")

    def update_status(self, message):
        """Update status label."""
        self.status_label.config(text=message)

    def start_analysis(self):
            api_key = self.api_key_entry.get()

            if not api_key or not self.pdf_path:
                messagebox.showerror("Error", "Please provide API key and select PDF file.")
                return
            
            self.start_button.config(state="disabled")
            self.restructure_button.config(state="disabled")
            self.simplify_button.config(state="disabled")
            self.update_status("Processing...")
            
            try:
                self.process_pdf_analysis(api_key)
            except Exception as e:
                messagebox.showerror("Error", f"An unexpected error occurred: {e}")
                self.update_status("Error!")
            finally:
                self.start_button.config(state="normal")
                self.restructure_button.config(state="normal")
                self.simplify_button.config(state="normal")
                
    def process_pdf_analysis(self, api_key):
        output_dir_path = Path(self.output_dir)
        output_dir_path.mkdir(parents=True, exist_ok=True)

        # Create output filename with timestamp
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        output_file = output_dir_path / f"{self.pdf_path.stem}_{timestamp}.md"
        self.output_file = output_file # Save the output file for restructuring button

        # Initialize analyzer
        analyzer = PDFAnalyzer(api_key)

        try:
            # Analyze content
            prompt = """
Please analyze this lecture slides and provide a comprehensive, well-structured extraction of its content. Follow these guidelines:

1. Text Extraction:
   - Extract all visible text, maintaining the original hierarchy and structure
   - Preserve section headers, bullet points, and numbered lists
   - Capture any footnotes or additional annotations

2. Mathematical Content:
   - Format all equations using LaTeX syntax
   - Use $ symbols for inline equations
   - Use $$ symbols for block/display equations
   - Preserve all mathematical symbols, subscripts, and superscripts
   - Include any mathematical definitions, theorems, or proofs

3. Context and Flow:
   - Maintain the logical flow of ideas
   - Connect related concepts naturally
   - Preserve any cross-references or connections to previous content

Please organize the content in a clear, readable format while maintaining academic precision. If there are multiple topics on the slide, separate them with appropriate headings or transitions and dont add explanations from your self. 
"""
            results = analyzer.analyze_pdf(self.pdf_path, prompt)
            if results:
                # Save markdown
                analyzer.save_markdown_results(results, output_file)
                self.markdown_content = results

                # Print success message in messagebox
                messagebox.showinfo("Success", f"Analysis complete! Results saved to: \n{output_file}\nYou can now click on Restructure Markdown for more readable output, or Simplify Markdown for simplified output.")
                self.update_status("Analysis complete!")
        
        except Exception as e:
             messagebox.showerror("Error", f"PDF analysis failed: {e}")

    def restructure_markdown(self):
        if not self.markdown_content:
            messagebox.showerror("Error", "No markdown content available to restructure")
            return

        if not self.output_file:
            messagebox.showerror("Error", "No output file generated. Please run analysis first.")
            return
        
        self.restructure_button.config(state="disabled")
        self.start_button.config(state="disabled")
        self.simplify_button.config(state="disabled")
        self.update_status("Restructuring...")

        try:
           analyzer = PDFAnalyzer(self.api_key_entry.get())
           timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
           restructured_output_file = self.output_file.with_stem(f"{self.output_file.stem}_restructured_{timestamp}")
           analyzer.restructure_markdown(self.markdown_content, restructured_output_file)
           self.update_status("Markdown Restructured!")
        except Exception as e:
            messagebox.showerror("Error", f"An unexpected error occurred: {e}")
            self.update_status("Restructuring failed!")
        finally:
             self.restructure_button.config(state="normal")
             self.start_button.config(state="normal")
             self.simplify_button.config(state="normal")
    
    def simplify_markdown(self):
        if not self.markdown_content:
            messagebox.showerror("Error", "No markdown content available to simplify.")
            return

        if not self.output_file:
            messagebox.showerror("Error", "No output file generated. Please run analysis first.")           
            return
        
        self.simplify_button.config(state="disabled")
        self.start_button.config(state="disabled")
        self.restructure_button.config(state="disabled")
        self.update_status("Simplifying...")

        try:
            analyzer = PDFAnalyzer(self.api_key_entry.get())
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            simplified_output_file = self.output_file.with_stem(f"{self.output_file.stem}_simplified_{timestamp}")
            analyzer.simplify_markdown(self.markdown_content, simplified_output_file)
            self.update_status("Markdown Simplified!")
        except Exception as e:
            messagebox.showerror("Error", f"An unexpected error occurred: {e}")
            self.update_status("Simplification failed!")
        finally:
            self.simplify_button.config(state="normal")
            self.start_button.config(state="normal")
            self.restructure_button.config(state="normal")


def main():
    root = tk.Tk()
    app = App(root)
    root.mainloop()

if __name__ == "__main__":
    main()