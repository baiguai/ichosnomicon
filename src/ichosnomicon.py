import tkinter as tk
from tkinter import ttk, filedialog, messagebox
import sqlite3
import os
import sys
import shutil
import fnmatch
import threading
from pathlib import Path
import json
from datetime import datetime

#[/Introduction]
#|   Welcome to Ichosnomicon!!
#|
#|   This is a test article.
#~

#@_structure=Project Structure=../

#@_coderoot=/Source Code

#> Mutagen Imports
#|  
#|  ----
#>>
try:
    from mutagen.mp3 import MP3
    from mutagen.id3 import ID3
    from mutagen.id3._frames import TIT2, TPE1, TALB, TDRC, TRCK, TCON, TPE2, COMM
    from mutagen.flac import FLAC
    from mutagen.oggvorbis import OggVorbis
    from mutagen.mp4 import MP4
    from mutagen.easyid3 import EasyID3
    from mutagen._file import File as MutagenFile
    MUTAGEN_AVAILABLE = True
except ImportError:
    MUTAGEN_AVAILABLE = False
#<<
#~

#> Pygame Imports
#|
#| ----
#>>
try:
    import pygame
    pygame.mixer.init()
    PYGAME_AVAILABLE = True
except ImportError:
    PYGAME_AVAILABLE = False
#<<
#~

#> Themes
#|
#| ----
#>>
THEMES = {
    'Midnight': {
        'bg': '#121212',
        'fg': '#bfd0f8',
        'select_bg': '#121212',
        'select_fg': '#ffffff',
        'button_bg': '#2a2a2a',
        'entry_bg': '#121212',
        'entry_fg': '#bfd0f8',
        'accent': '#808080',
        'accent_hover': '#a0a0a0',
        'border': '#2a2a2a',
        'highlight': '#808080',
    },

    'Dracula': {
        'bg': '#282a36',
        'fg': '#f8f8f2',
        'select_bg': '#282a36',
        'select_fg': '#282a36',
        'button_bg': '#44475a',
        'entry_bg': '#21222c',
        'entry_fg': '#f8f8f2',
        'accent': '#bd93f9',
        'accent_hover': '#ff79c6',
        'border': '#44475a',
        'highlight': '#bd93f9',
    },
    'Nord': {
        'bg': '#2e3440',
        'fg': '#eceff4',
        'select_bg': '#2e3440',
        'select_fg': '#2e3440',
        'button_bg': '#3b4252',
        'entry_bg': '#2e3440',
        'entry_fg': '#eceff4',
        'accent': '#88c0d0',
        'accent_hover': '#8fbcbb',
        'border': '#4c566a',
        'highlight': '#88c0d0',
    },
    'Gruvbox Dark': {
        'bg': '#282828',
        'fg': '#ebdbb2',
        'select_bg': '#282828',
        'select_fg': '#282828',
        'button_bg': '#3c3836',
        'entry_bg': '#1d2021',
        'entry_fg': '#ebdbb2',
        'accent': '#d79921',
        'accent_hover': '#fabd2f',
        'border': '#504945',
        'highlight': '#d79921',
    },
    'Solarized Dark': {
        'bg': '#002b36',
        'fg': '#93a1a1',
        'select_bg': '#002b36',
        'select_fg': '#fdf6e3',
        'button_bg': '#073642',
        'entry_bg': '#002b36',
        'entry_fg': '#93a1a1',
        'accent': '#268bd2',
        'accent_hover': '#2aa198',
        'border': '#073642',
        'highlight': '#268bd2',
    },
    'Monokai': {
        'bg': '#272822',
        'fg': '#f8f8f2',
        'select_bg': '#272822',
        'select_fg': '#272822',
        'button_bg': '#3e3d32',
        'entry_bg': '#1e1f1c',
        'entry_fg': '#f8f8f2',
        'accent': '#a6e22e',
        'accent_hover': '#66d9ef',
        'border': '#49483e',
        'highlight': '#a6e22e',
    },
    'Tokyo Night': {
        'bg': '#1a1b26',
        'fg': '#c0caf5',
        'select_bg': '#1a1b26',
        'select_fg': '#1a1b26',
        'button_bg': '#24283b',
        'entry_bg': '#16161e',
        'entry_fg': '#c0caf5',
        'accent': '#7aa2f7',
        'accent_hover': '#bb9af7',
        'border': '#414868',
        'highlight': '#7aa2f7',
    },
    'One Dark': {
        'bg': '#282c34',
        'fg': '#abb2bf',
        'select_bg': '#282c34',
        'select_fg': '#282c34',
        'button_bg': '#3e4451',
        'entry_bg': '#21252b',
        'entry_fg': '#abb2bf',
        'accent': '#61afef',
        'accent_hover': '#c678dd',
        'border': '#3e4451',
        'highlight': '#61afef',
    },
    'Rose Pine': {
        'bg': '#191724',
        'fg': '#e0def4',
        'select_bg': '#191724',
        'select_fg': '#191724',
        'button_bg': '#26233a',
        'entry_bg': '#1f1d2e',
        'entry_fg': '#e0def4',
        'accent': '#c4a7e7',
        'accent_hover': '#ebbcba',
        'border': '#403d52',
        'highlight': '#c4a7e7',
    },
    'Console Bleak': {
        'bg': '#000000',
        'fg': '#e6e6e6',
        'select_bg': '#000000',
        'select_fg': '#000000',
        'button_bg': '#000000',
        'entry_bg': '#000000',
        'entry_fg': '#e6e6e6',
        'accent': '#e6e6e6',
        'accent_hover': '#ffffff',
        'border': '#333333',
        'highlight': '#e6e6e6',
    },
    'Console White': {
        'bg': '#000000',
        'fg': '#e6e6e6',
        'select_bg': '#000000',
        'select_fg': '#000000',
        'button_bg': '#1a1a1a',
        'entry_bg': '#000000',
        'entry_fg': '#e6e6e6',
        'accent': '#e6e6e6',
        'accent_hover': '#ffffff',
        'border': '#333333',
        'highlight': '#e6e6e6',
    },
    'Console Yellow': {
        'bg': '#000000',
        'fg': '#ffd700',
        'select_bg': '#000000',
        'select_fg': '#000000',
        'button_bg': '#1f1a00',
        'entry_bg': '#000000',
        'entry_fg': '#ffd700',
        'accent': '#ffd700',
        'accent_hover': '#fff27a',
        'border': '#4a3f00',
        'highlight': '#ffd700',
    },
    'Console Green': {
        'bg': '#000000',
        'fg': '#33ff33',
        'select_bg': '#000000',
        'select_fg': '#000000',
        'button_bg': '#0d1f0d',
        'entry_bg': '#000000',
        'entry_fg': '#33ff33',
        'accent': '#33ff33',
        'accent_hover': '#7dff7d',
        'border': '#1f4a1f',
        'highlight': '#33ff33',
    },
    'Console Red': {
        'bg': '#000000',
        'fg': '#ff5555',
        'select_bg': '#000000',
        'select_fg': '#000000',
        'button_bg': '#1f0d0d',
        'entry_bg': '#000000',
        'entry_fg': '#ff5555',
        'accent': '#ff5555',
        'accent_hover': '#ff8a8a',
        'border': '#4a1f1f',
        'highlight': '#ff5555',
    },
    'Synthwave': {
        'bg': '#1a0b2e',
        'fg': '#f8f8f2',
        'select_bg': '#1a0b2e',
        'select_fg': '#1a0b2e',
        'button_bg': '#2d1b4e',
        'entry_bg': '#12081f',
        'entry_fg': '#f8f8f2',
        'accent': '#ff2a6d',
        'accent_hover': '#05d9e8',
        'border': '#3d2a5a',
        'highlight': '#ff2a6d',
    },
    'Synthwave Sunset': {
        'bg': '#2b1055',
        'fg': '#ffd9f2',
        'select_bg': '#2b1055',
        'select_fg': '#2b1055',
        'button_bg': '#3f1d6e',
        'entry_bg': '#1e0a3c',
        'entry_fg': '#ffd9f2',
        'accent': '#ff7b00',
        'accent_hover': '#ff2a6d',
        'border': '#5a2d8a',
        'highlight': '#ff7b00',
    },
    'Miami Vice': {
        'bg': '#0d0221',
        'fg': '#e0e0ff',
        'select_bg': '#0d0221',
        'select_fg': '#0d0221',
        'button_bg': '#1a0b2e',
        'entry_bg': '#0d0221',
        'entry_fg': '#e0e0ff',
        'accent': '#f706cf',
        'accent_hover': '#00f0ff',
        'border': '#2a1b4a',
        'highlight': '#f706cf',
    },
    'Solarized Light': {
        'bg': '#fdf6e3',
        'fg': '#586e75',
        'select_bg': '#eee8d5',
        'select_fg': '#ffffff',
        'button_bg': '#eee8d5',
        'entry_bg': '#fffaf0',
        'entry_fg': '#586e75',
        'accent': '#268bd2',
        'accent_hover': '#2aa198',
        'border': '#d5cdb6',
        'highlight': '#268bd2',
    },
    'Gruvbox Light': {
        'bg': '#fbf1c7',
        'fg': '#3c3836',
        'select_bg': '#ebdbb2',
        'select_fg': '#fbf1c7',
        'button_bg': '#ebdbb2',
        'entry_bg': '#fff7d6',
        'entry_fg': '#3c3836',
        'accent': '#af3a03',
        'accent_hover': '#d65d0e',
        'border': '#d5c4a1',
        'highlight': '#af3a03',
    },
    'GitHub Light': {
        'bg': '#ffffff',
        'fg': '#24292f',
        'select_bg': '#f6f8fa',
        'select_fg': '#ffffff',
        'button_bg': '#f6f8fa',
        'entry_bg': '#ffffff',
        'entry_fg': '#24292f',
        'accent': '#0969da',
        'accent_hover': '#218bff',
        'border': '#d0d7de',
        'highlight': '#0969da',
    },
}
#<<
#~

#> Default Theme
#>>
DEFAULT_THEME = 'Midnight'
#<<
#~

#> Music Player Manager Class
#|
#| This is the class that does ALL the work.
class MusicPlaylistManager:
    #> Initializer
    def __init__(self, root):
        #> Root Variables
        #|
        #| ----
        #>>
        self.root = root
        self.root.title("Music Playlist Manager")
        self.root.geometry("1600x700")
        #<<
        #~
        
        #> Keyboard Bindings
        #|
        #| ----
        #>>
        self.root.bind('<Control-q>', lambda e: self.quit_app())
        self.root.bind('<Control-o>', lambda e: self.select_root())
        self.root.bind('<Control-f>', lambda e: self.focus_search())
        self.root.bind('<Control-m>', lambda e: self.focus_library())
        self.root.bind('<Control-n>', lambda e: self.scan_directory())
        self.root.bind('<Control-p>', lambda e: self.create_playlist_dialog())
        self.root.bind('<Delete>', lambda e: self.delete_selected_files())
        self.root.bind('<F2>', lambda e: self.rename_selected_file())
        self.root.bind('<F5>', lambda e: self.update_library_list())
        self.root.bind('<Control-a>', lambda e: self.select_all())
        self.root.bind('<Control-Shift-C>', lambda e: self.copy_file_path())
        self.root.bind('<Control-Shift-T>', lambda e: self.edit_tags(e))
        self.root.bind('<Control-Shift-D>', lambda e: self.show_duplicate_comparison_dialog())
        self.root.bind('<Control-Shift-P>', lambda e: self.toggle_playback())
        self.root.bind('<Control-Shift-L>', lambda e: self.show_loop_info())
        self.root.bind('<Control-slash>', lambda e: self.show_command_palette())
        self.root.bind('<Control-Key-slash>', lambda e: self.show_command_palette())
        self.root.bind('<question>', lambda e: self.show_help())
        self.root.bind('<greater>', lambda e: self.seek_playback(5))
        self.root.bind('<less>', lambda e: self.seek_playback(-5))
        self.root.bind('<underscore>', lambda e: self.adjust_volume(-5))
        self.root.bind('<plus>', lambda e: self.adjust_volume(5))
        self.root.bind('<Escape>', lambda e: self.clear_selection())
        #<<
        #~
        
        #> Audio Playback State
        #|
        #| ----
        #>>
        self.currently_playing = None
        self.is_playing = False
        self.current_volume = 0.7
        #<<
        #~

        #> Selection runtime state
        #>>
        self.duration_cache = {}
        self.duration_request_id = 0
        self.song_length = 0
        self.is_seeking = False  # Flag to prevent update loop during manual seek
        self.song_start_time = 0  # Track when song started for accurate positioning
        self._wav_sound = None  # Sound object for WAV playback
        #<<
        #~
        
        #> App directory
        #| Use script location even when frozen by PyInstaller
        #|
        #| ----
        #>>
        if getattr(sys, 'frozen', False):
            import inspect
            script_path = Path(inspect.getfile(self.__class__))
            if script_path.name.startswith('music_mgr'):
                self.app_dir = Path(sys.argv[0]).parent.resolve()
            else:
                self.app_dir = Path(sys.executable).parent
        else:
            self.app_dir = Path(__file__).parent
        #<<
        #~
       
        #> Self Variables
        #|
        #| ----
        #>>
        self.music_root = None
        self.conn = None
        self.cursor = None
        
        # Config path is still in app directory
        self.config_path = self.app_dir / "config.json"
        self.playlists_path = self.app_dir / "playlists"
        
        # Create playlists directory if it doesn't exist
        self.playlists_path.mkdir(exist_ok=True)
        
        self.theme_name = DEFAULT_THEME
        self.load_config()
        self.apply_theme(self.theme_name)
        if self.music_root:
            self.load_database()
        self.create_widgets()
        if self.music_root:
            self.update_library_list()
        #<<
        #~
    #~ 

    #@m Apply Theme
    def apply_theme(self, theme_name, save=False):
        """Apply a named color theme to the application"""
        if theme_name not in THEMES:
            theme_name = DEFAULT_THEME
        self.theme_name = theme_name
        self.colors = dict(THEMES[theme_name])

        # Configure root window
        self.root.configure(bg=self.colors['bg'])

        # Configure ttk styles
        style = ttk.Style()
        style.theme_use('clam')

        # Configure general styles
        style.configure('.',
                       background=self.colors['bg'],
                       foreground=self.colors['fg'],
                       fieldbackground=self.colors['entry_bg'],
                       bordercolor=self.colors['border'],
                       darkcolor=self.colors['bg'],
                       lightcolor=self.colors['bg'],
                       troughcolor=self.colors['select_bg'],
                       selectbackground=self.colors['accent'],
                       selectforeground=self.colors['select_fg'])

        # Frame
        style.configure('TFrame', background=self.colors['bg'])

        # Label
        style.configure('TLabel',
                       background=self.colors['bg'],
                       foreground=self.colors['fg'])

        # Button
        style.configure('TButton',
                       background=self.colors['button_bg'],
                       foreground=self.colors['fg'],
                       bordercolor=self.colors['border'],
                       lightcolor=self.colors['button_bg'],
                       darkcolor=self.colors['button_bg'])
        style.map('TButton',
                 background=[('active', self.colors['accent']),
                           ('pressed', self.colors['accent_hover'])],
                 foreground=[('active', self.colors['select_fg'])])

        # Accent Button
        style.configure('Accent.TButton',
                       background=self.colors['accent'],
                       foreground=self.colors['select_fg'])
        style.map('Accent.TButton',
                 background=[('active', self.colors['accent_hover']),
                           ('pressed', self.colors['accent_hover'])])

        # Entry
        style.configure('TEntry',
                       fieldbackground=self.colors['entry_bg'],
                       foreground=self.colors['fg'],
                       bordercolor=self.colors['border'],
                       insertcolor=self.colors['fg'])

        # Treeview
        style.configure('Treeview',
                       background=self.colors['select_bg'],
                       foreground=self.colors['fg'],
                       fieldbackground=self.colors['select_bg'],
                       bordercolor=self.colors['border'])
        style.map('Treeview',
                 background=[('selected', self.colors['accent'])],
                 foreground=[('selected', self.colors['select_fg'])])
        style.configure('Treeview.Heading',
                       background=self.colors['button_bg'],
                       foreground=self.colors['fg'],
                       bordercolor=self.colors['border'])
        style.map('Treeview.Heading',
                 background=[('active', self.colors['accent'])])

        # Checkbutton
        style.configure('TCheckbutton',
                       background=self.colors['bg'],
                       foreground=self.colors['fg'])
        style.map('TCheckbutton',
                 background=[('active', self.colors['bg'])],
                 indicatorcolor=[('selected', self.colors['accent'])],
                 relief=[('selected', 'flat')])

        # Scale
        style.configure('TScale',
                       background=self.colors['bg'],
                       troughcolor=self.colors['select_bg'],
                       bordercolor=self.colors['border'])

        # Scrollbar
        for orient in ('Vertical', 'Horizontal'):
            style.configure(f'{orient}.TScrollbar',
                           background=self.colors['button_bg'],
                           troughcolor=self.colors['bg'],
                           bordercolor=self.colors['border'],
                           arrowcolor=self.colors['fg'])

        self._refresh_themed_widgets()

        if save:
            self.save_config()
    #~

    #@m Refresh Themed Widgets
    def _refresh_themed_widgets(self):
        """Recolor widgets that have explicit colors instead of ttk styles"""
        c = self.colors

        for widget in (getattr(self, 'root_label', None),
                       getattr(self, 'runtime_label', None),
                       getattr(self, 'now_playing_label', None)):
            if widget is not None:
                try:
                    widget.configure(foreground=c['accent'])
                except tk.TclError:
                    pass

        menu_options = {
            'bg': c['button_bg'],
            'fg': c['fg'],
            'activebackground': c['accent'],
            'activeforeground': c['select_fg'],
        }
        for menu in (getattr(self, 'recent_roots_menu', None),
                     getattr(self, 'context_menu', None)):
            if menu is not None:
                try:
                    menu.configure(**menu_options)
                except tk.TclError:
                    pass

        listbox_options = {
            'bg': c['entry_bg'],
            'fg': c['fg'],
            'selectbackground': c['accent'],
            'selectforeground': c['select_fg'],
            'highlightbackground': c['border'],
            'highlightcolor': c['accent'],
        }
        for listbox in (getattr(self, 'autocomplete_listbox', None),
                        getattr(self, '_theme_picker_listbox', None)):
            if listbox is not None:
                try:
                    listbox.configure(**listbox_options)
                except tk.TclError:
                    pass

        picker = getattr(self, '_theme_picker_dialog', None)
        if picker is not None:
            try:
                picker.configure(bg=c['bg'])
            except tk.TclError:
                pass

        hint = getattr(self, '_theme_picker_hint', None)
        if hint is not None:
            try:
                hint.configure(foreground=c['accent'])
            except tk.TclError:
                pass
    #~

    #@m Quit App
    def quit_app(self):
        """Cleanly close the application"""
        if PYGAME_AVAILABLE:
            if self._wav_sound is not None:
                self._wav_sound.stop()
            elif self.is_playing:
                pygame.mixer.music.stop()
        if self.conn:
            self.conn.close()
        self.root.quit()
    #~ 

    def focus_search(self):
        """Focus on the search field"""
        self.search_entry.focus_set()

    def focus_library(self):
        """Focus the music files list, selecting the first item if needed"""
        if not self.library_tree.selection():
            children = self.library_tree.get_children()
            if children:
                first = children[0]
                self.library_tree.selection_set(first)
                self.library_tree.focus(first)
                self.library_tree.see(first)
                self.update_selection_count()
        self.library_tree.focus_set()

    def _select_library_index(self, index):
        """Select and reveal a library row by index"""
        items = self.library_tree.get_children()
        if not items:
            return "break"
        index = max(0, min(len(items) - 1, index))
        item = items[index]
        self.library_tree.selection_set(item)
        self.library_tree.focus(item)
        self.library_tree.see(item)
        self.update_selection_count()
        return "break"

    def move_library_selection(self, delta):
        """Move the library selection up or down"""
        selection = self.library_tree.selection()
        index = self.library_tree.index(selection[0]) + delta if selection else 0
        return self._select_library_index(index)

    def select_library_last(self):
        """Select the last row in the library"""
        return self._select_library_index(len(self.library_tree.get_children()) - 1)
    
    def delete_selected_files(self):
        """Delete all selected files"""
        selected_items = self.library_tree.selection()
        if not selected_items:
            return

        if len(selected_items) == 1:
            # Use existing single file delete method
            self.delete_file()
        else:
            # Bulk delete
            count = len(selected_items)
            if not messagebox.askyesno("Confirm Delete", 
                                       f"Are you sure you want to delete {count} selected files?\n\n"
                                       "This action cannot be undone!"):
                return
            
            deleted = 0
            errors = []
            
            for item_id in selected_items:
                try:
                    item = self.library_tree.item(item_id)
                    song_id = item['text']
                    filename = item['values'][0]
                    
                    # Get file path
                    self.cursor.execute("SELECT relative_path FROM songs WHERE id = ?", (song_id,))
                    row = self.cursor.fetchone()
                    if row:
                        file_path = Path(self.music_root) / row[0]
                        
                        # Delete file
                        if file_path.exists():
                            file_path.unlink()
                        
                        # Remove from database
                        self.cursor.execute("DELETE FROM songs WHERE id = ?", (song_id,))
                        deleted += 1
                    else:
                        errors.append(f"{filename}: Not found in database")
                        
                except Exception as e:
                    errors.append(f"{filename}: {str(e)}")
            
            self.conn.commit()
            self.update_library_list()
            
            msg = f"Successfully deleted {deleted} files."
            if errors:
                msg += f"\n\nErrors:\n" + "\n".join(errors[:5])
                if len(errors) > 5:
                    msg += f"\n... and {len(errors) - 5} more errors"
            
            messagebox.showinfo("Bulk Delete Complete", msg)
    
    def rename_selected_file(self):
        """Rename the selected file"""
        selection = self.library_tree.selection()
        if selection:
            self.rename_file()
    
    def select_all(self):
        """Select all items in the library tree"""
        all_items = self.library_tree.get_children()
        self.library_tree.selection_set(all_items)
        self.update_selection_count()
    
    def clear_selection(self):
        """Clear all selections"""
        self.library_tree.selection_remove(self.library_tree.selection())
        self.update_selection_count()

    def toggle_show_duplicates(self):
        """Toggle the Show Duplicates filter"""
        self.show_duplicates_var.set(not self.show_duplicates_var.get())

    def clear_filters(self):
        """Clear all library filters"""
        self.search_var.set('')
        self.tag_filter_var.set('')
        self.artist_filter_var.set('')
        self.album_filter_var.set('')
        self.path_filter_var.set('')

    def get_commands(self):
        """Return the list of commands shown in the command palette.

        Each entry is (label, keywords, callback). Add new commands here;
        keywords are extra terms that help the filter find the command.
        """
        commands = [
            ("Edit ID3 Metadata", "id3 tags mp3 metadata", self.edit_id3_metadata),
            ("Edit Tags", "tags edit selected", lambda: self.edit_tags(None)),
            ("Bulk Edit Tags", "tags bulk edit multiple", self.bulk_edit_tags_dialog),
            ("Rename File", "rename filename selected", self.rename_selected_file),
            ("Delete File(s)", "delete remove selected", self.delete_selected_files),
            ("Copy File Path", "copy path clipboard file", self.copy_file_path),
            ("Copy Directory Path", "copy path clipboard directory folder", self.copy_directory_path),
            ("Create Playlist", "playlist create new", self.create_playlist_dialog),
            ("Manage Playlists", "playlist manage open load delete export", self.manage_playlists_dialog),
            ("Select Music Root", "root directory folder select", self.select_root),
            ("Select Previous Music Root", "root previous recent history music folder", self.show_recent_roots_dialog),
            ("Scan Directory", "scan refresh directory library", self.scan_directory),
            ("Add Files", "add import files", self.add_files),
            ("Refresh Library", "refresh reload list", self.update_library_list),
            ("Select All", "select all files", self.select_all),
            ("Clear Selection", "deselect clear selection", self.clear_selection),
            ("Play / Stop Selected", "play stop pause audio", self.toggle_playback),
            ("Show Loop / BPM Info", "loop bpm tempo info", self.show_loop_info),
            ("Compare Duplicates", "duplicates compare diff", self.show_duplicate_comparison_dialog),
            ("Toggle Show Duplicates", "duplicates filter toggle show", self.toggle_show_duplicates),
            ("Clear All Filters", "filters clear reset search tags artist album path", self.clear_filters),
            ("Focus Search", "focus search filter", self.focus_search),
            ("Focus Tags Filter", "focus tags filter", lambda: self.tag_filter_entry.focus_set()),
            ("Focus Artist Filter", "focus artist filter", lambda: self.artist_filter_entry.focus_set()),
            ("Focus Album Filter", "focus album filter", lambda: self.album_filter_entry.focus_set()),
            ("Focus Path Filter", "focus path filter", lambda: self.path_filter_entry.focus_set()),
            ("Focus Music Files", "focus music files list library", self.focus_library),
        ]

        sort_columns = [
            ('ID', '#0'),
            ('Filename', 'Filename'),
            ('Path', 'Path'),
            ('Artist', 'Artist'),
            ('Album', 'Album'),
            ('Tags', 'Tags'),
        ]
        for label, column in sort_columns:
            commands.append(
                (f"Sort {label} Ascending",
                 f"sort column {label} asc ascending a-z",
                 lambda c=column: self.sort_column(c, False)))
            commands.append(
                (f"Sort {label} Descending",
                 f"sort column {label} desc descending z-a",
                 lambda c=column: self.sort_column(c, True)))

        commands.append(("Change Color Theme",
                         "theme color appearance dark light picker",
                         self.show_theme_picker))
        commands.append(("Keyboard Shortcuts", "help shortcuts keys", self.show_help))
        commands.append(("Quit", "quit exit close application", self.quit_app))

        return commands

    def show_command_palette(self):
        """Show a filterable command palette (Ctrl+/)"""
        if getattr(self, '_command_palette', None) is not None:
            try:
                if self._command_palette.winfo_exists():
                    self._command_palette.lift()
                    self._command_palette_entry.focus_set()
                    return
            except tk.TclError:
                pass

        dialog = tk.Toplevel(self.root)
        self._command_palette = dialog
        dialog.title("Command Palette")
        dialog.geometry("560x420")
        dialog.transient(self.root)
        dialog.configure(bg=self.colors['bg'])

        dialog.update_idletasks()
        x = (dialog.winfo_screenwidth() // 2) - (dialog.winfo_width() // 2)
        y = (dialog.winfo_screenheight() // 3) - (dialog.winfo_height() // 2)
        dialog.geometry(f"+{x}+{y}")

        filter_var = tk.StringVar()
        entry = ttk.Entry(dialog, textvariable=filter_var)
        entry.pack(fill=tk.X, padx=12, pady=(12, 6))
        self._command_palette_entry = entry

        list_frame = ttk.Frame(dialog)
        list_frame.pack(fill=tk.BOTH, expand=True, padx=12)

        scrollbar = ttk.Scrollbar(list_frame, orient=tk.VERTICAL)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

        listbox = tk.Listbox(list_frame, exportselection=False, activestyle='none',
                             takefocus=0,
                             bg=self.colors['entry_bg'],
                             fg=self.colors['fg'],
                             selectbackground=self.colors['accent'],
                             selectforeground=self.colors['select_fg'],
                             highlightthickness=1,
                             highlightbackground=self.colors['border'],
                             highlightcolor=self.colors['accent'],
                             yscrollcommand=scrollbar.set)
        listbox.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.config(command=listbox.yview)

        ttk.Label(dialog, text="↑/↓ navigate   Enter run   Esc clear filter / close",
                  foreground=self.colors['accent']).pack(pady=8)

        commands = self.get_commands()
        matches = []

        def refresh(*args):
            query = filter_var.get().strip().lower()
            terms = query.split()
            matches.clear()
            matches.extend(
                command for command in commands
                if all(term in f"{command[0]} {command[1]}".lower() for term in terms)
            )
            listbox.delete(0, tk.END)
            for label, _keywords, _callback in matches:
                listbox.insert(tk.END, label)
            if matches:
                listbox.selection_set(0)
                listbox.activate(0)

        def move_selection(delta):
            if not matches:
                return
            current = listbox.curselection()
            index = current[0] if current else 0
            index = max(0, min(len(matches) - 1, index + delta))
            listbox.selection_clear(0, tk.END)
            listbox.selection_set(index)
            listbox.activate(index)
            listbox.see(index)

        def execute(event=None):
            selection = listbox.curselection()
            if not selection:
                return "break"
            callback = matches[selection[0]][2]
            dialog.destroy()
            self.root.after(0, callback)
            return "break"

        def on_escape(event=None):
            if filter_var.get().strip():
                filter_var.set('')
                return "break"
            dialog.destroy()
            return "break"

        filter_var.trace('w', refresh)
        entry.bind('<Down>', lambda e: (move_selection(1), "break")[1])
        entry.bind('<Up>', lambda e: (move_selection(-1), "break")[1])
        entry.bind('<Return>', execute)
        entry.bind('<KP_Enter>', execute)
        entry.bind('<Escape>', on_escape)
        listbox.bind('<Down>', lambda e: (move_selection(1), "break")[1])
        listbox.bind('<Up>', lambda e: (move_selection(-1), "break")[1])
        listbox.bind('<Return>', execute)
        listbox.bind('<Double-Button-1>', execute)
        dialog.bind('<Escape>', on_escape)
        dialog.protocol("WM_DELETE_WINDOW", dialog.destroy)

        refresh()
        entry.focus_set()

    def show_theme_picker(self):
        """Show the color theme picker with live preview"""
        existing = getattr(self, '_theme_picker_dialog', None)
        if existing is not None:
            try:
                if existing.winfo_exists():
                    existing.lift()
                    existing.focus_force()
                    return
            except tk.TclError:
                pass

        previous_theme = self.theme_name
        theme_names = list(THEMES.keys())

        dialog = tk.Toplevel(self.root)
        self._theme_picker_dialog = dialog
        dialog.title("Color Theme")
        dialog.geometry("360x480")
        dialog.transient(self.root)
        try:
            dialog.grab_set()
        except tk.TclError:
            pass
        dialog.configure(bg=self.colors['bg'])

        dialog.update_idletasks()
        x = (dialog.winfo_screenwidth() // 2) - (dialog.winfo_width() // 2)
        y = (dialog.winfo_screenheight() // 2) - (dialog.winfo_height() // 2)
        dialog.geometry(f"+{x}+{y}")

        ttk.Label(dialog, text="Choose a color theme",
                  font=('TkDefaultFont', 11, 'bold')).pack(pady=(14, 8))

        list_frame = ttk.Frame(dialog)
        list_frame.pack(fill=tk.BOTH, expand=True, padx=14, pady=(0, 8))

        scrollbar = ttk.Scrollbar(list_frame, orient=tk.VERTICAL)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

        listbox = tk.Listbox(list_frame, exportselection=False, activestyle='none',
                             bg=self.colors['entry_bg'],
                             fg=self.colors['fg'],
                             selectbackground=self.colors['accent'],
                             selectforeground=self.colors['select_fg'],
                             highlightthickness=1,
                             highlightbackground=self.colors['border'],
                             highlightcolor=self.colors['accent'],
                             yscrollcommand=scrollbar.set)
        listbox.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.config(command=listbox.yview)
        self._theme_picker_listbox = listbox

        for name in theme_names:
            listbox.insert(tk.END, name)

        hint = ttk.Label(dialog, text="↑/↓ preview   Enter apply   Esc cancel",
                         foreground=self.colors['accent'])
        hint.pack(pady=8)
        self._theme_picker_hint = hint

        def preview(event=None):
            selection = listbox.curselection()
            if selection:
                self.apply_theme(theme_names[selection[0]])

        def close(revert):
            self._theme_picker_dialog = None
            self._theme_picker_listbox = None
            self._theme_picker_hint = None
            if revert:
                self.apply_theme(previous_theme)
            dialog.destroy()

        def apply_and_close(event=None):
            selection = listbox.curselection()
            if selection:
                self.apply_theme(theme_names[selection[0]], save=True)
            close(revert=False)
            return "break"

        def cancel(event=None):
            close(revert=True)
            return "break"

        index = theme_names.index(previous_theme) if previous_theme in theme_names else 0
        listbox.selection_set(index)
        listbox.activate(index)
        listbox.see(index)

        listbox.bind('<<ListboxSelect>>', preview)
        listbox.bind('<Return>', apply_and_close)
        listbox.bind('<KP_Enter>', apply_and_close)
        listbox.bind('<Double-Button-1>', apply_and_close)
        listbox.bind('<Escape>', cancel)
        dialog.bind('<Escape>', cancel)
        dialog.protocol("WM_DELETE_WINDOW", cancel)

        listbox.focus_set()

    def show_help(self, event=None):
        """Show keyboard shortcuts help dialog"""
        if event is not None and self._text_input_has_focus():
            return
        shortcuts = [
            ("Ctrl+Q", "Quit application"),
            ("Ctrl+O", "Select music root directory"),
            ("Ctrl+/", "Open command palette"),
            ("?", "Show keyboard shortcuts"),
            ("Ctrl+F", "Focus search field"),
            ("Ctrl+M", "Focus music files list"),
            ("Ctrl+N", "Scan directory"),
            ("Ctrl+P", "Create playlist"),
            ("Ctrl+Shift+P", "Play / Stop selected song"),
            ("Ctrl+Shift+L", "Show loop/BPM info"),
            ("Shift+.", "Skip forward 5 seconds"),
            ("Shift+,", "Skip back 5 seconds"),
            ("Shift+-", "Lower volume"),
            ("Shift+=", "Raise volume"),
            ("Ctrl+A", "Select all"),
            ("Ctrl+Shift+C", "Copy file path"),
            ("Ctrl+Shift+T", "Edit tags"),
            ("Ctrl+Shift+D", "Compare selected duplicate files"),
            ("Delete", "Delete selected file(s)"),
            ("F2", "Rename selected file"),
            ("F5", "Refresh library list"),
            ("j / k", "Move selection down / up (library focused)"),
            ("g / G", "Jump to first / last file (library focused)"),
            ("Escape", "Clear selection"),
        ]

        dialog = tk.Toplevel(self.root)
        dialog.title("Keyboard Shortcuts")
        dialog.geometry("450x350")
        dialog.transient(self.root)
        dialog.grab_set()
        dialog.configure(bg=self.colors['bg'])

        dialog.update_idletasks()
        x = (dialog.winfo_screenwidth() // 2) - (dialog.winfo_width() // 2)
        y = (dialog.winfo_screenheight() // 2) - (dialog.winfo_height() // 2)
        dialog.geometry(f"+{x}+{y}")

        ttk.Label(dialog, text="Keyboard Shortcuts",
                 font=('TkDefaultFont', 12, 'bold')).pack(pady=15)

        frame = ttk.Frame(dialog)
        frame.pack(fill=tk.BOTH, expand=True, padx=20)

        canvas = tk.Canvas(frame, bg=self.colors['bg'], highlightthickness=0)
        scrollbar = ttk.Scrollbar(frame, orient="vertical", command=canvas.yview)
        inner = ttk.Frame(canvas)
        inner.bind("<Configure>", lambda e: canvas.configure(scrollregion=canvas.bbox("all")))
        canvas.create_window((0, 0), window=inner, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)
        canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        for key, desc in shortcuts:
            row = ttk.Frame(inner)
            row.pack(fill=tk.X, pady=3)
            ttk.Label(row, text=key, font=('TkDefaultFont', 9, 'bold'),
                     foreground=self.colors['accent']).pack(side=tk.LEFT, padx=(0, 15))
            ttk.Label(row, text=desc).pack(side=tk.LEFT)

        close_btn = ttk.Button(dialog, text="Close", command=dialog.destroy, width=15)
        close_btn.pack(pady=15)
        dialog.bind('<Escape>', lambda e: dialog.destroy())

    def show_loop_info(self):
        """Show loop/BPM info for the selected file"""
        selection = self.library_tree.selection()
        if not selection:
            messagebox.showwarning("No Selection", "Please select a song first")
            return

        item = self.library_tree.item(selection[0])
        song_id = item['text']
        filename = item['values'][0]

        self.cursor.execute("SELECT relative_path FROM songs WHERE id = ?", (song_id,))
        row = self.cursor.fetchone()
        if not row:
            messagebox.showerror("Error", "Song not found in database")
            return

        file_path = Path(self.music_root) / row[0]
        if not file_path.exists():
            messagebox.showerror("Error", f"File not found: {file_path}")
            return

        duration = 0
        if MUTAGEN_AVAILABLE:
            try:
                audio_file = MutagenFile(file_path)
                if audio_file is not None and hasattr(audio_file, 'info'):
                    duration = audio_file.info.length
            except:
                pass

        if duration <= 0:
            messagebox.showerror("Error", "Could not determine file duration")
            return

        dialog = tk.Toplevel(self.root)
        dialog.title("Loop / BPM Info")
        dialog.geometry("550x380")
        dialog.transient(self.root)
        dialog.grab_set()
        dialog.configure(bg=self.colors['bg'])

        dialog.update_idletasks()
        x = (dialog.winfo_screenwidth() // 2) - (dialog.winfo_width() // 2)
        y = (dialog.winfo_screenheight() // 2) - (dialog.winfo_height() // 2)
        dialog.geometry(f"+{x}+{y}")

        ttk.Label(dialog, text="Loop Information",
                 font=('TkDefaultFont', 12, 'bold')).pack(pady=10)

        info_frame = ttk.Frame(dialog)
        info_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=5)

        ttk.Label(info_frame, text=f"File: {filename}",
                 font=('TkDefaultFont', 9, 'bold')).pack(anchor=tk.W)

        dur_min = int(duration // 60)
        dur_sec = int(duration % 60)
        ttk.Label(info_frame, text=f"Duration: {dur_min}:{dur_sec:02d}").pack(anchor=tk.W, pady=(5, 10))

        is_long = duration > 30
        if is_long:
            warn_frame = ttk.Frame(info_frame)
            warn_frame.pack(fill=tk.X, pady=(0, 10))
            warn_label = ttk.Label(warn_frame,
                text="⚠ This file is over 30 seconds long and is likely\na full song, not a loop sample.",
                foreground='#ffcc00', justify=tk.LEFT)
            warn_label.pack(anchor=tk.W)

        ttk.Separator(info_frame, orient='horizontal').pack(fill=tk.X, pady=5)

        bpm_frame = ttk.Frame(info_frame)
        bpm_frame.pack(fill=tk.X)

        ttk.Label(bpm_frame, text="If this is a loop in 4/4 time:",
                 font=('TkDefaultFont', 9, 'bold')).pack(anchor=tk.W, pady=(0, 5))

        note_lengths = [('1/1', 4), ('1/2', 2), ('1/4', 1), ('1/8', 0.5),
                        ('1/16', 0.25), ('1/32', 0.125), ('1/64', 0.0625)]

        for num_beats, beat_duration in [(4, duration), (8, duration), (16, duration)]:
            measures_count = num_beats // 4
            bpm = round((num_beats * 60) / duration)
            row_frame = ttk.Frame(bpm_frame)
            row_frame.pack(fill=tk.X, pady=2)
            ttk.Label(row_frame,
                     text=f"{measures_count} measure{'s' if measures_count > 1 else ''}:",
                     width=14, anchor=tk.W).pack(side=tk.LEFT)
            ttk.Label(row_frame, text=f"{bpm} BPM",
                     foreground=self.colors['accent'],
                     font=('TkDefaultFont', 9, 'bold')).pack(side=tk.LEFT, padx=5)

            beat_sec = 60 / bpm
            note_frame = ttk.Frame(bpm_frame)
            note_frame.pack(fill=tk.X, pady=(0, 2), padx=(14, 0))
            note_text = "  ".join(f"{nl}:{beat_sec * beats:.3f}s" for nl, beats in note_lengths)
            ttk.Label(note_frame, text=note_text,
                     font=('TkDefaultFont', 8),
                     foreground='#888888').pack(anchor=tk.W)

        ttk.Button(dialog, text="Close", command=dialog.destroy, width=15).pack(pady=15)
        dialog.bind('<Escape>', lambda e: dialog.destroy())

    def load_database(self):
        """Load or create database in the music root directory"""
        if not self.music_root:
            return
        
        # Store database in the music root directory
        db_path = Path(self.music_root) / ".music_manager.db"
        
        # Close existing connection if any
        if self.conn:
            self.conn.close()
            
        self.conn = sqlite3.connect(str(db_path))
        self.cursor = self.conn.cursor()
        self.init_database()
        
    def init_database(self):
        """Initialize SQLite database"""
        if not self.conn:
            return
            
        # Create tables
        self.cursor.execute('''
            CREATE TABLE IF NOT EXISTS songs (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                relative_path TEXT UNIQUE NOT NULL,
                filename TEXT NOT NULL,
                tags TEXT,
                artist TEXT,
                album TEXT
            )
        ''')
        
        # Check if we need to add the new columns to existing database
        self.cursor.execute("PRAGMA table_info(songs)")
        columns = [col[1] for col in self.cursor.fetchall()]
        
        if 'artist' not in columns:
            self.cursor.execute("ALTER TABLE songs ADD COLUMN artist TEXT")
        if 'album' not in columns:
            self.cursor.execute("ALTER TABLE songs ADD COLUMN album TEXT")
        
        if 'last_modified' not in columns:
            self.cursor.execute("ALTER TABLE songs ADD COLUMN last_modified REAL")
        
        self.conn.commit()
        
    def load_config(self):
        """Load configuration including music root directory"""
        self.last_root_dir = ''
        self.last_playlist_dir = ''
        self.last_export_dir = ''
        self.recent_roots = []
        self.theme_name = DEFAULT_THEME
        if self.config_path.exists():
            try:
                with open(self.config_path, 'r') as f:
                    config = json.load(f)
                    self.music_root = config.get('music_root')
                    self.last_root_dir = config.get('last_root_dir', '')
                    self.last_playlist_dir = config.get('last_playlist_dir', '')
                    self.last_export_dir = config.get('last_export_dir', '')
                    recent_roots = config.get('recent_roots', [])
                    if isinstance(recent_roots, list):
                        self.recent_roots = [r for r in recent_roots if isinstance(r, str)]
                    theme = config.get('theme', DEFAULT_THEME)
                    if theme in THEMES:
                        self.theme_name = theme
            except (json.JSONDecodeError, IOError) as e:
                print(f"Warning: Could not load config file: {e}")
                print("Creating new config file...")
                # Optionally backup the corrupted file
                if self.config_path.exists():
                    backup_path = self.config_path.with_suffix('.json.backup')
                    shutil.copy(self.config_path, backup_path)
                    print(f"Backed up corrupted config to: {backup_path}")
                # Initialize with default values
                self.music_root = None

        if self.music_root and self.music_root not in self.recent_roots:
            self.recent_roots.insert(0, self.music_root)

    def save_config(self):
        """Save configuration"""
        config = {
            'music_root': self.music_root,
            'last_root_dir': self.last_root_dir,
            'last_playlist_dir': self.last_playlist_dir,
            'last_export_dir': self.last_export_dir,
            'recent_roots': self.recent_roots,
            'theme': self.theme_name,
        }
        with open(self.config_path, 'w') as f:
            json.dump(config, f)
            
    def create_widgets(self):
        """Create the GUI layout"""
        
        # Top frame - Music root selection
        top_frame = ttk.Frame(self.root, padding="10")
        top_frame.pack(fill=tk.X)
        
        ttk.Label(top_frame, text="Music Root Directory:").pack(side=tk.LEFT)
        self.root_label = ttk.Label(top_frame, text=self.music_root or "Not set", 
                                     foreground=self.colors['accent'])
        self.root_label.pack(side=tk.LEFT, padx=10)
        
        ttk.Button(top_frame, text="Select Root", 
                   command=self.select_root).pack(side=tk.LEFT)
        self.recent_roots_menu = tk.Menu(self.root, tearoff=0,
                                         bg=self.colors['button_bg'],
                                         fg=self.colors['fg'],
                                         activebackground=self.colors['accent'],
                                         activeforeground=self.colors['select_fg'])
        self.recent_roots_button = ttk.Button(top_frame, text="▼", width=3,
                                              command=self.show_recent_roots_menu)
        self.recent_roots_button.pack(side=tk.LEFT, padx=(2, 0))
        ttk.Button(top_frame, text="Add Files", 
                   command=self.add_files).pack(side=tk.LEFT, padx=5)
        ttk.Button(top_frame, text="Scan Directory", 
                   command=self.scan_directory).pack(side=tk.LEFT, padx=5)
        
        # Separator
        ttk.Separator(top_frame, orient='vertical').pack(side=tk.LEFT, fill=tk.Y, padx=20)
        
        # Selection info
        selection_frame = ttk.Frame(top_frame)
        selection_frame.pack(side=tk.LEFT, padx=5)
        self.selection_label = ttk.Label(selection_frame, text="0 selected")
        self.selection_label.pack(anchor=tk.W)
        self.runtime_label = ttk.Label(selection_frame, text="", 
                                       foreground=self.colors['accent'])
        self.runtime_label.pack(anchor=tk.W)
        
        ttk.Button(top_frame, text="Create Playlist", 
                   command=self.create_playlist_dialog).pack(side=tk.LEFT, padx=5)
        
        # Play button
        self.play_button = ttk.Button(top_frame, text="▶ Play", 
                                      command=self.toggle_playback)
        self.play_button.pack(side=tk.LEFT, padx=5)
        
        self.now_playing_label = ttk.Label(top_frame, text="", 
                                           foreground=self.colors['accent'])
        self.now_playing_label.pack(side=tk.LEFT, padx=10)

        # Seek bar
        self.seek_slider = ttk.Scale(top_frame, from_=0, to=100, orient=tk.HORIZONTAL,
                                     length=300, command=self.on_seek)
        self.seek_slider.pack(side=tk.LEFT, padx=5)
        self.seek_slider.config(state='disabled')

        # Time labels
        self.time_label = ttk.Label(top_frame, text="0:00 / 0:00", width=12)
        self.time_label.pack(side=tk.LEFT, padx=5)

        self.now_playing_label = ttk.Label(top_frame, text="", 
                                           foreground=self.colors['accent'])
        self.now_playing_label.pack(side=tk.LEFT, padx=10)

        # Volume control
        ttk.Label(top_frame, text="Volume:").pack(side=tk.LEFT, padx=(10, 5))

        self.volume_label = ttk.Label(top_frame, text=f"{int(self.current_volume * 100)}%",
                                       width=4)
        self.volume_slider = ttk.Scale(top_frame, from_=0, to=100, orient=tk.HORIZONTAL,
                                        length=100, command=self.on_volume_change)
        self.volume_slider.set(self.current_volume * 100)
        self.volume_slider.pack(side=tk.LEFT, padx=5)

        self.volume_label.pack(side=tk.LEFT)

        self.now_playing_label = ttk.Label(top_frame, text="", 
                                           foreground=self.colors['accent'])
        self.now_playing_label.pack(side=tk.LEFT, padx=10)
        
        # Main frame
        main_frame = ttk.Frame(self.root)
        main_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        self.create_library_view(main_frame)
        
    def create_library_view(self, parent):
        """Create the library management view"""
        
        # Search frame
        search_frame = ttk.Frame(parent, padding="10")
        search_frame.pack(fill=tk.X)
        
        ttk.Label(search_frame, text="Search:").pack(side=tk.LEFT)
        self.search_var = tk.StringVar()
        self.search_var.trace('w', lambda *args: self.update_library_list())
        self.search_entry = ttk.Entry(search_frame, textvariable=self.search_var, width=40)
        self.search_entry.pack(side=tk.LEFT, padx=5)
        
        ttk.Label(search_frame, text="Tags:").pack(side=tk.LEFT, padx=(20, 5))
        self.tag_filter_var = tk.StringVar()
        self.tag_filter_var.trace('w', lambda *args: self.update_library_list())
        self.tag_filter_entry = ttk.Entry(search_frame, textvariable=self.tag_filter_var, width=20)
        self.tag_filter_entry.pack(side=tk.LEFT)
        
        ttk.Label(search_frame, text="Artist:").pack(side=tk.LEFT, padx=(20, 5))
        self.artist_filter_var = tk.StringVar()
        self.artist_filter_var.trace('w', lambda *args: self.update_library_list())
        self.artist_filter_entry = ttk.Entry(search_frame, textvariable=self.artist_filter_var, width=20)
        self.artist_filter_entry.pack(side=tk.LEFT)
        
        ttk.Label(search_frame, text="Album:").pack(side=tk.LEFT, padx=(20, 5))
        self.album_filter_var = tk.StringVar()
        self.album_filter_var.trace('w', lambda *args: self.update_library_list())
        self.album_filter_entry = ttk.Entry(search_frame, textvariable=self.album_filter_var, width=20)
        self.album_filter_entry.pack(side=tk.LEFT)

        ttk.Label(search_frame, text="Path:").pack(side=tk.LEFT, padx=(20, 5))
        self.path_filter_var = tk.StringVar()
        self.path_filter_var.trace('w', lambda *args: self.update_library_list())
        self.path_filter_entry = ttk.Entry(search_frame, textvariable=self.path_filter_var, width=20)
        self.path_filter_entry.pack(side=tk.LEFT)

        self.show_duplicates_var = tk.BooleanVar()
        self.show_duplicates_var.trace('w', lambda *args: self.update_library_list())
        duplicates_check = ttk.Checkbutton(search_frame, text="Show Duplicates", variable=self.show_duplicates_var)
        duplicates_check.pack(side=tk.LEFT, padx=(20, 5))
        
        # Library list with scrollbar
        list_frame = ttk.Frame(parent)
        list_frame.pack(fill=tk.BOTH, expand=True, padx=10)
        
        scrollbar = ttk.Scrollbar(list_frame)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        self.library_tree = ttk.Treeview(list_frame, columns=('Filename', 'Path', 'Artist', 'Album', 'Tags'), 
                                          yscrollcommand=scrollbar.set, selectmode='extended')
        self.library_tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.config(command=self.library_tree.yview)
        
        self.library_tree.heading('#0', text='ID')
        self.library_tree.heading('Filename', text='Filename')
        self.library_tree.heading('Path', text='Path')
        self.library_tree.heading('Artist', text='Artist')
        self.library_tree.heading('Album', text='Album')
        self.library_tree.heading('Tags', text='Tags')
        
        self.library_tree.column('#0', width=50)
        self.library_tree.column('Filename', width=250)
        self.library_tree.column('Path', width=300)
        self.library_tree.column('Artist', width=150)
        self.library_tree.column('Album', width=150)
        self.library_tree.column('Tags', width=200)
        
        self.library_tree.bind('<Double-Button-1>', self.edit_tags)
        self.library_tree.bind('<Button-3>', self.show_context_menu)
        self.library_tree.bind('<<TreeviewSelect>>', self.update_selection_count)
        self.library_tree.bind('<KeyPress-j>', lambda e: self.move_library_selection(1))
        self.library_tree.bind('<KeyPress-k>', lambda e: self.move_library_selection(-1))
        self.library_tree.bind('<KeyPress-g>', lambda e: self._select_library_index(0))
        self.library_tree.bind('<KeyPress-G>', lambda e: self.select_library_last())
        

        
        # Bind column headers for sorting
        for col in ['#0', 'Filename', 'Path', 'Artist', 'Album', 'Tags']:
            self.library_tree.heading(col, command=lambda c=col: self.sort_column(c, False))
        
        # Store sort state
        self.sort_column_name = None
        self.sort_reverse = False
        
        # Create context menu with dark theme
        self.context_menu = tk.Menu(self.library_tree, tearoff=0,
                                    bg=self.colors['button_bg'],
                                    fg=self.colors['fg'],
                                    activebackground=self.colors['accent'],
                                    activeforeground=self.colors['select_fg'])
        self.context_menu.add_command(label="Rename File", command=self.rename_file)
        self.context_menu.add_command(label="Edit ID3 Metadata", command=self.edit_id3_metadata)
        self.context_menu.add_separator()
        self.context_menu.add_command(label="Copy File Path", command=self.copy_file_path)
        self.context_menu.add_command(label="Copy Directory Path", command=self.copy_directory_path)
        self.context_menu.add_command(label="Delete File", command=self.delete_file)
        
        # Autocomplete frame (initially hidden)
        self.autocomplete_frame = ttk.Frame(parent)
        # Initially hidden, will be positioned at bottom when shown
        
        # Autocomplete listbox
        self.autocomplete_listbox = tk.Listbox(self.autocomplete_frame, height=6,
                                             bg=self.colors['entry_bg'],
                                             fg=self.colors['fg'],
                                             selectbackground=self.colors['accent'],
                                             selectforeground=self.colors['select_fg'],
                                             borderwidth=1,
                                             relief='solid',
                                             exportselection=False)
        self.autocomplete_scrollbar = ttk.Scrollbar(self.autocomplete_frame, orient="vertical", 
                                                  command=self.autocomplete_listbox.yview)
        self.autocomplete_listbox.configure(yscrollcommand=self.autocomplete_scrollbar.set)
        
        self.autocomplete_listbox.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        self.autocomplete_scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        # Hide autocomplete frame initially
        self.autocomplete_frame.pack_forget()
        
        # Edit frame
        edit_frame = ttk.Frame(parent, padding="10")
        edit_frame.pack(fill=tk.X)
        
        ttk.Label(edit_frame, text="Selected song tags:").pack(side=tk.LEFT)
        self.tag_edit_var = tk.StringVar()
        self.tag_entry = ttk.Entry(edit_frame, textvariable=self.tag_edit_var, width=50)
        tag_edit_entry = self.tag_entry
        tag_edit_entry.pack(side=tk.LEFT, padx=5)
        
        # Bind events for autocomplete
        self.tag_edit_var.trace('w', self.on_tag_entry_change)
        self.tag_entry.bind('<KeyRelease>', self.on_tag_key_release)
        self.tag_entry.bind('<Return>', self.on_tag_enter)
        self.tag_entry.bind('<Escape>', self.hide_autocomplete)
        self.tag_entry.bind('<FocusOut>', self.on_tag_entry_focus_out)
        self.tag_entry.bind('<Down>', lambda e: self.select_autocomplete_suggestion(1))
        self.tag_entry.bind('<Up>', lambda e: self.select_autocomplete_suggestion(-1))
        self.autocomplete_listbox.bind('<<ListboxSelect>>', self.on_autocomplete_listbox_select)
        self.autocomplete_listbox.bind('<Double-Button-1>', self.on_autocomplete_listbox_double_click)
        
        ttk.Button(edit_frame, text="Update Tags", 
                   command=self.update_tags).pack(side=tk.LEFT)
        ttk.Button(edit_frame, text="Bulk Edit Tags", 
                   command=self.bulk_edit_tags_dialog).pack(side=tk.LEFT, padx=5)

        ttk.Frame(edit_frame).pack(side=tk.LEFT, fill=tk.X, expand=True)
        ttk.Button(edit_frame, text=" ? ", width=4,
                   command=self.show_help).pack(side=tk.RIGHT)

    def update_selection_count(self, event=None):
        """Update the selection count and total runtime labels"""
        selected_items = self.library_tree.selection()
        selected = len(selected_items)
        self.selection_label.config(text=f"{selected} selected")
        
        if not selected:
            self.runtime_label.config(text="")
            return
        
        song_ids = [self.library_tree.item(item)['text'] for item in selected_items]
        
        if not MUTAGEN_AVAILABLE:
            self.runtime_label.config(text="")
            return
        
        if all(song_id in self.duration_cache for song_id in song_ids):
            total = sum(self.duration_cache[song_id] or 0 for song_id in song_ids)
            self.runtime_label.config(
                text=f"Total runtime: {self.format_duration(total)}")
            return
        
        self.runtime_label.config(text="Total runtime: ...")
        self.duration_request_id += 1
        request_id = self.duration_request_id
        
        # Resolve paths on the main thread (sqlite is not thread-safe)
        paths = {}
        for song_id in song_ids:
            if song_id in self.duration_cache:
                continue
            self.cursor.execute(
                "SELECT relative_path FROM songs WHERE id = ?", (song_id,))
            row = self.cursor.fetchone()
            if row:
                paths[song_id] = Path(self.music_root) / row[0]
        
        if not paths:
            total = sum(self.duration_cache[song_id] or 0 for song_id in song_ids)
            self.runtime_label.config(
                text=f"Total runtime: {self.format_duration(total)}")
            return
        
        thread = threading.Thread(
            target=self._compute_selected_runtime,
            args=(request_id, song_ids, paths),
            daemon=True)
        thread.start()
    
    def _compute_selected_runtime(self, request_id, song_ids, paths):
        """Background worker: read durations of selected files and total them"""
        for song_id, file_path in paths.items():
            duration = None
            try:
                if file_path.exists():
                    audio_file = MutagenFile(file_path)
                    if audio_file is not None and hasattr(audio_file, 'info') \
                            and hasattr(audio_file.info, 'length'):
                        duration = audio_file.info.length
            except Exception:
                duration = None
            self.duration_cache[song_id] = duration
        
        if request_id != self.duration_request_id:
            return
        
        total = sum(self.duration_cache[song_id] or 0 for song_id in song_ids)
        self.root.after(0, lambda: self._apply_runtime_label(request_id, total))
    
    def _apply_runtime_label(self, request_id, total):
        """Update the runtime label if this is still the latest selection"""
        if request_id == self.duration_request_id:
            self.runtime_label.config(
                text=f"Total runtime: {self.format_duration(total)}")
    
    def format_duration(self, seconds):
        """Format a duration in seconds as H:MM:SS or M:SS"""
        seconds = int(round(seconds))
        hours = seconds // 3600
        minutes = (seconds % 3600) // 60
        secs = seconds % 60
        if hours > 0:
            return f"{hours}:{minutes:02d}:{secs:02d}"
        return f"{minutes}:{secs:02d}"
    
    def sort_column(self, col, reverse):
        """Sort treeview contents when a column header is clicked"""
        # Get all items
        items = [(self.library_tree.set(item, col), item) for item in self.library_tree.get_children('')]
        
        # Sort items
        if col == '#0':
            # Sort by ID (numeric)
            items.sort(key=lambda x: int(self.library_tree.item(x[1])['text']), reverse=reverse)
        else:
            # Sort alphabetically, case-insensitive
            items.sort(key=lambda x: x[0].lower(), reverse=reverse)
        
        # Rearrange items in sorted positions
        for index, (val, item) in enumerate(items):
            self.library_tree.move(item, '', index)
        
        # Update column heading to show sort direction
        col_name = col if col != '#0' else 'ID'
        arrow = ' ↓' if reverse else ' ↑'
        
        # Reset all column headers
        self.library_tree.heading('#0', text='ID')
        self.library_tree.heading('Filename', text='Filename')
        self.library_tree.heading('Path', text='Path')
        self.library_tree.heading('Artist', text='Artist')
        self.library_tree.heading('Album', text='Album')
        self.library_tree.heading('Tags', text='Tags')
        
        # Add arrow to sorted column
        if col == '#0':
            self.library_tree.heading('#0', text='ID' + arrow)
        else:
            self.library_tree.heading(col, text=col + arrow)
        
        # Store sort state
        self.sort_column_name = col
        self.sort_reverse = reverse
        
        # Reverse sort next time
        self.library_tree.heading(col, command=lambda: self.sort_column(col, not reverse))
    
    def toggle_playback(self):
        """Play or stop the selected song"""
        if not PYGAME_AVAILABLE:
            messagebox.showerror("Error", 
                               "pygame library not installed.\n"
                               "Install it with: pip install pygame")
            return
        
        selection = self.library_tree.selection()
        if not selection:
            if self.is_playing:
                self.stop_playback()
            else:
                messagebox.showwarning("Warning", "Please select a song to play")
            return
        
        # Get the selected song
        item = self.library_tree.item(selection[0])
        song_id = item['text']
        
        # If already playing this song, stop it
        if self.is_playing and self.currently_playing == song_id:
            self.stop_playback()
            return
        
        # Stop current playback if playing different song
        if self.is_playing:
            self.stop_playback()
        
        # Get file path
        self.cursor.execute("SELECT relative_path, filename FROM songs WHERE id = ?", (song_id,))
        row = self.cursor.fetchone()
        if not row:
            messagebox.showerror("Error", "Song not found in database")
            return
        
        file_path = Path(self.music_root) / row[0]
        filename = row[1]
        
        if not file_path.exists():
            messagebox.showerror("Error", f"File not found: {file_path}")
            return
        
        try:
            is_wav = file_path.suffix.lower() == '.wav'

            if is_wav:
                self._wav_sound = pygame.mixer.Sound(str(file_path))
                self._wav_sound.set_volume(self.current_volume)
                self._wav_sound.play()
                self.song_length = self._wav_sound.get_length()
                self.song_start_time = 0
            else:
                pygame.mixer.music.load(str(file_path))
                pygame.mixer.music.set_volume(self.current_volume)
                pygame.mixer.music.play()

                # Get song length
                try:
                    if MUTAGEN_AVAILABLE:
                        audio_file = MutagenFile(file_path)
                        if audio_file is not None and hasattr(audio_file, 'info'):
                            self.song_length = audio_file.info.length
                        else:
                            self.song_length = 0
                    else:
                        self.song_length = 0
                except:
                    self.song_length = 0
                self.song_start_time = 0

            self.is_playing = True
            self.currently_playing = song_id
            self.play_button.config(text="⏸ Stop")
            self.now_playing_label.config(text=f"♪ {filename}")

            # Enable seek bar and start updating it
            if self.song_length > 0 and not is_wav:
                self.seek_slider.config(state='normal')
                self.seek_slider.set(0)
                total_time = self.format_time(self.song_length)
                self.time_label.config(text=f"0:00 / {total_time}")
                self.update_seek_bar()
            else:
                self.seek_slider.config(state='disabled')
                if self.song_length > 0:
                    total_time = self.format_time(self.song_length)
                    self.time_label.config(text=f"0:00 / {total_time}")
                else:
                    self.time_label.config(text="--:-- / --:--")

            # Check when song finishes playing
            self.check_playback_status()
            
        except Exception as e:
            messagebox.showerror("Error", f"Failed to play audio: {str(e)}")
            self.stop_playback()
    
    def stop_playback(self):
        """Stop audio playback"""
        if PYGAME_AVAILABLE:
            if self._wav_sound is not None:
                self._wav_sound.stop()
                self._wav_sound = None
            elif self.is_playing:
                pygame.mixer.music.stop()
        
        self.is_playing = False
        self.currently_playing = None
        self.song_length = 0
        self.song_start_time = 0
        self.is_seeking = False
        self._wav_sound = None
        self.play_button.config(text="▶ Play")
        self.now_playing_label.config(text="")
        self.seek_slider.config(state='disabled')
        self.seek_slider.set(0)
        self.time_label.config(text="0:00 / 0:00")
    
    def check_playback_status(self):
        """Check if audio is still playing and update UI accordingly"""
        if self.is_playing:
            still_playing = False
            if self._wav_sound is not None:
                # Check all channels for this sound
                for i in range(pygame.mixer.get_num_channels()):
                    ch = pygame.mixer.Channel(i)
                    if ch.get_sound() == self._wav_sound:
                        still_playing = True
                        break
            else:
                still_playing = pygame.mixer.music.get_busy()

            if not still_playing:
                self.stop_playback()
            else:
                self.root.after(100, self.check_playback_status)

    def on_seek(self, value):
        """Handle seek bar changes"""
        if not PYGAME_AVAILABLE or self.song_length <= 0:
            return
        
        # Only allow seeking if we have a valid song loaded
        if not self.currently_playing:
            return
        
        # Mark that we're seeking
        self.is_seeking = True
        
        # Get the desired position in seconds
        position = (float(value) / 100) * self.song_length
        
        # Get the current file path
        self.cursor.execute("SELECT relative_path FROM songs WHERE id = ?", (self.currently_playing,))
        row = self.cursor.fetchone()
        if not row:
            self.is_seeking = False
            return
        
        file_path = Path(self.music_root) / row[0]
        
        try:
            # Reload the music file and play from position
            pygame.mixer.music.load(str(file_path))
            pygame.mixer.music.set_volume(self.current_volume)
            
            # For MP3 files, set_pos works in seconds
            pygame.mixer.music.play(start=position)
            
            # Update start time for accurate position tracking
            self.song_start_time = position
            
            # Resume playing state
            if not self.is_playing:
                self.is_playing = True
                self.play_button.config(text="⏸ Stop")
                self.check_playback_status()
            
        except Exception as e:
            print(f"Seek error: {e}")
        
        finally:
            # Re-enable the update loop after a short delay
            self.root.after(200, lambda: setattr(self, 'is_seeking', False))

    def update_seek_bar(self):
        """Update the seek bar position based on current playback position"""
        if not self.is_playing or not PYGAME_AVAILABLE:
            return
            
        if not self.is_seeking:
            try:
                # Get current position in milliseconds, convert to seconds
                pos_ms = pygame.mixer.music.get_pos()
                
                # get_pos() returns time since start of current play, not file position
                # Add the start time offset for accurate position
                if pos_ms >= 0:
                    current_pos = (pos_ms / 1000.0) + self.song_start_time
                    
                    # Clamp to song length
                    if current_pos > self.song_length:
                        current_pos = self.song_length
                    
                    if self.song_length > 0:
                        # Update slider position
                        percentage = (current_pos / self.song_length) * 100
                        self.seek_slider.set(percentage)
                        
                        # Update time label
                        current_time = self.format_time(current_pos)
                        total_time = self.format_time(self.song_length)
                        self.time_label.config(text=f"{current_time} / {total_time}")
            except Exception as e:
                print(f"Seek bar update error: {e}")
        
        # Continue updating every 100ms while playing
        if self.is_playing:
            self.root.after(100, self.update_seek_bar)

    def format_time(self, seconds):
        """Format seconds into MM:SS"""
        minutes = int(seconds // 60)
        secs = int(seconds % 60)
        return f"{minutes}:{secs:02d}"

    def on_volume_change(self, value):
        """Handle volume slider changes"""
        if PYGAME_AVAILABLE:
            self.current_volume = float(value) / 100
            self.volume_label.config(text=f"{int(float(value))}%")
            pygame.mixer.music.set_volume(self.current_volume)
            if self._wav_sound is not None:
                self._wav_sound.set_volume(self.current_volume)

    def _text_input_has_focus(self):
        """Return True when a text field has keyboard focus"""
        widget = self.root.focus_get()
        if widget is None:
            return False
        try:
            return widget.winfo_class() in ('Entry', 'TEntry', 'Text', 'TCombobox',
                                            'Spinbox', 'TSpinbox')
        except tk.TclError:
            return False

    def seek_playback(self, seconds):
        """Seek forward or backward in the current song by seconds"""
        if self._text_input_has_focus():
            return None
        if not PYGAME_AVAILABLE or self._wav_sound is not None:
            return "break"
        if not self.is_playing or not self.currently_playing or self.song_length <= 0:
            return "break"

        pos_ms = pygame.mixer.music.get_pos()
        current_pos = self.song_start_time
        if pos_ms >= 0:
            current_pos += pos_ms / 1000.0
        target = max(0.0, min(self.song_length, current_pos + seconds))
        self.on_seek((target / self.song_length) * 100)
        return "break"

    def adjust_volume(self, delta):
        """Change the playback volume by delta percentage points"""
        if self._text_input_has_focus():
            return None
        new_volume = max(0.0, min(1.0, self.current_volume + delta / 100.0))
        self.volume_slider.set(new_volume * 100)
        self.on_volume_change(new_volume * 100)
        return "break"

    def create_playlist_dialog(self):
        """Show dialog to create a playlist from selected songs"""
        selected_items = self.library_tree.selection()
        
        if not selected_items:
            messagebox.showwarning("No Selection", "Please select songs to add to the playlist")
            return
        
        # Create dialog
        dialog = tk.Toplevel(self.root)
        dialog.title("Create Playlist")
        dialog.geometry("600x450")
        dialog.transient(self.root)
        dialog.grab_set()
        dialog.configure(bg=self.colors['bg'])
        
        # Center the dialog
        dialog.update_idletasks()
        x = (dialog.winfo_screenwidth() // 2) - (dialog.winfo_width() // 2)
        y = (dialog.winfo_screenheight() // 2) - (dialog.winfo_height() // 2)
        dialog.geometry(f"+{x}+{y}")
        
        # Title
        ttk.Label(dialog, text=f"Create Playlist ({len(selected_items)} songs)", 
                 font=('TkDefaultFont', 12, 'bold')).pack(pady=15)
        
        # Playlist name
        name_frame = ttk.Frame(dialog)
        name_frame.pack(fill=tk.X, padx=20, pady=10)
        
        ttk.Label(name_frame, text="Playlist Name:").pack(side=tk.LEFT)
        playlist_name_var = tk.StringVar(value="My Playlist")
        name_entry = ttk.Entry(name_frame, textvariable=playlist_name_var, width=40)
        name_entry.pack(side=tk.LEFT, padx=10, fill=tk.X, expand=True)
        name_entry.select_range(0, tk.END)
        name_entry.focus_set()
        
        # Options frame
        options_frame = ttk.LabelFrame(dialog, text="Playlist Type", padding="15")
        options_frame.pack(fill=tk.X, padx=20, pady=10)
        
        playlist_type = tk.StringVar(value="folder")
        
        ttk.Radiobutton(options_frame, text="Folder - Copy files to a new folder", 
                       variable=playlist_type, value="folder").pack(anchor=tk.W, pady=5)
        
        ttk.Radiobutton(options_frame, text="M3U Playlist - Create .m3u playlist file", 
                       variable=playlist_type, value="m3u").pack(anchor=tk.W, pady=5)
        
        ttk.Radiobutton(options_frame, text="PLS Playlist - Create .pls playlist file", 
                       variable=playlist_type, value="pls").pack(anchor=tk.W, pady=5)
        
        ttk.Separator(options_frame, orient='horizontal').pack(fill=tk.X, pady=5)
        
        add_timestamp_var = tk.BooleanVar(value=False)
        ttk.Checkbutton(options_frame, text="Add timestamp to filenames (_yyyymmddHHmmss)", 
                       variable=add_timestamp_var).pack(anchor=tk.W, pady=2)
        
        # Destination
        dest_frame = ttk.Frame(dialog)
        dest_frame.pack(fill=tk.X, padx=20, pady=10)
        
        ttk.Label(dest_frame, text="Destination:").pack(side=tk.LEFT)
        dest_label = ttk.Label(dest_frame, text="Not selected", foreground="#808080")
        dest_label.pack(side=tk.LEFT, padx=10)
        
        destination = {'path': None}
        
        def select_dest():
            if playlist_type.get() == "folder":
                path = filedialog.askdirectory(title="Select Destination Folder",
                                               initialdir=self.last_playlist_dir or None)
            else:
                path = filedialog.asksaveasfilename(
                    title="Save Playlist File",
                    initialdir=self.last_playlist_dir or None,
                    defaultextension=f".{playlist_type.get()}",
                    filetypes=[(f"{playlist_type.get().upper()} Files", f"*.{playlist_type.get()}")]
                )
            
            if path:
                destination['path'] = path
                self.last_playlist_dir = path if playlist_type.get() == "folder" else str(Path(path).parent)
                self.save_config()
                dest_label.config(text=path, foreground=self.colors['accent'])
        
        ttk.Button(dest_frame, text="Browse...", command=select_dest).pack(side=tk.LEFT)
        
        # Spacer
        ttk.Frame(dialog).pack(fill=tk.BOTH, expand=True)
        
        # Button frame
        button_frame = ttk.Frame(dialog)
        button_frame.pack(side=tk.BOTTOM, fill=tk.X, pady=15)
        
        # Center the buttons
        button_container = ttk.Frame(button_frame)
        button_container.pack()
        
        def create_playlist():
            playlist_name = playlist_name_var.get().strip()
            
            if not destination['path']:
                messagebox.showerror("Error", "Please select a destination")
                return
            
            try:
                # Get selected song info
                songs = []
                for item_id in selected_items:
                    item = self.library_tree.item(item_id)
                    song_id = item['text']
                    self.cursor.execute("SELECT relative_path, filename FROM songs WHERE id = ?", (song_id,))
                    row = self.cursor.fetchone()
                    if row:
                        songs.append({'relative_path': row[0], 'filename': row[1]})
                
                if playlist_type.get() == "folder":
                    # Create folder and copy files
                    if playlist_name:
                        playlist_dir = Path(destination['path']) / playlist_name
                        if playlist_dir.exists():
                            if not messagebox.askyesno("Confirm", 
                                                       f"Folder '{playlist_name}' already exists. Overwrite?"):
                                return
                            shutil.rmtree(playlist_dir)
                        playlist_dir.mkdir(parents=True)
                        folder_label = f"'{playlist_name}'"
                    else:
                        playlist_dir = Path(destination['path'])
                        folder_label = "destination folder"
                    
                    # Create progress dialog
                    progress_dialog = tk.Toplevel(dialog)
                    progress_dialog.title("Creating Playlist")
                    progress_dialog.geometry("500x150")
                    progress_dialog.transient(dialog)
                    progress_dialog.grab_set()
                    progress_dialog.configure(bg=self.colors['bg'])

                    progress_dialog.update_idletasks()
                    x = dialog.winfo_x() + (dialog.winfo_width() // 2) - (progress_dialog.winfo_width() // 2)
                    y = dialog.winfo_y() + (dialog.winfo_height() // 2) - (progress_dialog.winfo_height() // 2)
                    progress_dialog.geometry(f"+{x}+{y}")

                    ttk.Label(progress_dialog, text=f"Copying files to {folder_label}...",
                             font=('TkDefaultFont', 10, 'bold')).pack(pady=10)

                    progress_label = ttk.Label(progress_dialog, text=f"0 / {len(songs)}")
                    progress_label.pack(pady=5)

                    progress_bar = ttk.Progressbar(progress_dialog, length=400, mode='determinate', maximum=len(songs))
                    progress_bar.pack(pady=10)

                    current_file_label = ttk.Label(progress_dialog, text="", wraplength=450)
                    current_file_label.pack(pady=5)
                    
                    copied = 0
                    index_digits = len(str(len(songs)))
                    timestamp_base = datetime.now().strftime("_%Y%m%d%H%M%S") if add_timestamp_var.get() else ""
                    
                    for idx, song in enumerate(songs):
                        source = Path(self.music_root) / song['relative_path']
                        if timestamp_base:
                            index_str = str(idx + 1).zfill(index_digits)
                            timestamp_str = f"{timestamp_base}_{index_str}"
                            if '.' in song['filename']:
                                name, ext = song['filename'].rsplit('.', 1)
                                new_filename = f"{name}{timestamp_str}.{ext}"
                            else:
                                new_filename = f"{song['filename']}{timestamp_str}"
                        else:
                            new_filename = song['filename']
                        destination_file = playlist_dir / new_filename
                        
                        progress_label.config(text=f"{idx + 1} / {len(songs)}")
                        current_file_label.config(text=f"Copying: {new_filename}")
                        progress_dialog.update()

                        try:
                            shutil.copy2(source, destination_file)
                            copied += 1
                        except Exception as e:
                            print(f"Error copying {song['filename']}: {e}")

                        progress_bar['value'] = idx + 1
                        progress_dialog.update()
                    
                    progress_dialog.destroy()
                    
                    if playlist_name:
                        msg = f"Created playlist folder with {copied} files at:\n{playlist_dir}"
                    else:
                        msg = f"Copied {copied} files to:\n{playlist_dir}"
                    messagebox.showinfo("Success", msg)
                
                elif playlist_type.get() == "m3u":
                    # Create M3U playlist
                    playlist_file = Path(destination['path'])
                    
                    with open(playlist_file, 'w', encoding='utf-8') as f:
                        f.write("#EXTM3U\n")
                        for song in songs:
                            full_path = Path(self.music_root) / song['relative_path']
                            f.write(f"{full_path}\n")
                    
                    messagebox.showinfo("Success", 
                                       f"Created M3U playlist with {len(songs)} songs at:\n{playlist_file}")
                
                elif playlist_type.get() == "pls":
                    # Create PLS playlist
                    playlist_file = Path(destination['path'])
                    
                    with open(playlist_file, 'w', encoding='utf-8') as f:
                        f.write("[playlist]\n")
                        for idx, song in enumerate(songs, 1):
                            full_path = Path(self.music_root) / song['relative_path']
                            f.write(f"File{idx}={full_path}\n")
                        f.write(f"NumberOfEntries={len(songs)}\n")
                        f.write("Version=2\n")
                    
                    messagebox.showinfo("Success", 
                                       f"Created PLS playlist with {len(songs)} songs at:\n{playlist_file}")
                
                dialog.destroy()
                
            except Exception as e:
                messagebox.showerror("Error", f"Failed to create playlist: {str(e)}")
        
        ttk.Button(button_container, text="Create", command=create_playlist, 
                  style='Accent.TButton', width=15).pack(side=tk.LEFT, padx=5)
        ttk.Button(button_container, text="Cancel", command=dialog.destroy, 
                  width=15).pack(side=tk.LEFT, padx=5)
        
        # Bind Enter key
        dialog.bind('<Return>', lambda e: create_playlist())
        dialog.bind('<Escape>', lambda e: dialog.destroy())
    
    def manage_playlists_dialog(self):
        """Show dialog to manage saved playlists"""
        dialog = tk.Toplevel(self.root)
        dialog.title("Manage Playlists")
        dialog.geometry("700x500")
        dialog.transient(self.root)
        dialog.grab_set()
        dialog.configure(bg=self.colors['bg'])
        
        # Center the dialog
        dialog.update_idletasks()
        x = (dialog.winfo_screenwidth() // 2) - (dialog.winfo_width() // 2)
        y = (dialog.winfo_screenheight() // 2) - (dialog.winfo_height() // 2)
        dialog.geometry(f"+{x}+{y}")
        
        # Title
        ttk.Label(dialog, text="Saved Playlists", 
                 font=('TkDefaultFont', 12, 'bold')).pack(pady=15)
        
        # Playlist list with scrollbar
        list_frame = ttk.Frame(dialog)
        list_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=10)
        
        scrollbar = ttk.Scrollbar(list_frame)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        playlist_tree = ttk.Treeview(list_frame, columns=('Name', 'Type', 'Songs', 'Path'), 
                                   yscrollcommand=scrollbar.set, selectmode='browse')
        playlist_tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.config(command=playlist_tree.yview)
        
        playlist_tree.heading('#0', text='ID')
        playlist_tree.heading('Name', text='Name')
        playlist_tree.heading('Type', text='Type')
        playlist_tree.heading('Songs', text='Songs')
        playlist_tree.heading('Path', text='Path')
        
        playlist_tree.column('#0', width=50)
        playlist_tree.column('Name', width=150)
        playlist_tree.column('Type', width=80)
        playlist_tree.column('Songs', width=80)
        playlist_tree.column('Path', width=300)
        
        # Load existing playlists
        self.load_saved_playlists(playlist_tree)
        
        # Button frame
        button_frame = ttk.Frame(dialog)
        button_frame.pack(side=tk.BOTTOM, fill=tk.X, pady=15)
        
        def load_playlist():
            selection = playlist_tree.selection()
            if not selection:
                messagebox.showwarning("No Selection", "Please select a playlist to load")
                return
            
            item = playlist_tree.item(selection[0])
            playlist_path = item['values'][3]
            
            if not Path(playlist_path).exists():
                messagebox.showerror("Error", f"Playlist file not found: {playlist_path}")
                return
            
            # Load playlist and filter library
            self.load_playlist_to_library(playlist_path)
            dialog.destroy()
        
        def delete_playlist():
            selection = playlist_tree.selection()
            if not selection:
                messagebox.showwarning("No Selection", "Please select a playlist to delete")
                return
            
            item = playlist_tree.item(selection[0])
            playlist_name = item['values'][0]
            playlist_path = item['values'][3]
            
            if not messagebox.askyesno("Confirm Delete", 
                                       f"Are you sure you want to delete '{playlist_name}'?"):
                return
            
            try:
                Path(playlist_path).unlink()
                playlist_tree.delete(selection[0])
                messagebox.showinfo("Success", f"Playlist '{playlist_name}' deleted")
            except Exception as e:
                messagebox.showerror("Error", f"Failed to delete playlist: {str(e)}")
        
        def export_playlist():
            selection = playlist_tree.selection()
            if not selection:
                messagebox.showwarning("No Selection", "Please select a playlist to export")
                return
            
            item = playlist_tree.item(selection[0])
            playlist_path = item['values'][3]
            
            export_path = filedialog.asksaveasfilename(
                title="Export Playlist",
                initialdir=self.last_export_dir or None,
                defaultextension=".json",
                filetypes=[("JSON Files", "*.json"), ("All Files", "*.*")]
            )
            
            if export_path:
                self.last_export_dir = str(Path(export_path).parent)
                self.save_config()
                try:
                    import shutil
                    shutil.copy2(playlist_path, export_path)
                    messagebox.showinfo("Success", f"Playlist exported to: {export_path}")
                except Exception as e:
                    messagebox.showerror("Error", f"Failed to export playlist: {str(e)}")
        
        # Center buttons
        button_container = ttk.Frame(button_frame)
        button_container.pack()
        
        ttk.Button(button_container, text="Load", command=load_playlist, 
                  style='Accent.TButton', width=12).pack(side=tk.LEFT, padx=5)
        ttk.Button(button_container, text="Delete", command=delete_playlist, 
                  width=12).pack(side=tk.LEFT, padx=5)
        ttk.Button(button_container, text="Export", command=export_playlist, 
                  width=12).pack(side=tk.LEFT, padx=5)
        ttk.Button(button_container, text="Close", command=dialog.destroy, 
                  width=12).pack(side=tk.LEFT, padx=5)
        
        # Bind double-click to load
        playlist_tree.bind('<Double-Button-1>', lambda e: load_playlist())
        
        # Bind Escape key
        dialog.bind('<Escape>', lambda e: dialog.destroy())
    
    def load_saved_playlists(self, tree):
        """Load saved playlists into the treeview"""
        # Clear existing items
        tree.delete(*tree.get_children())
        
        # Scan for playlist files
        playlist_files = []
        
        # Look for .m3u files
        for m3u_file in self.playlists_path.glob("*.m3u"):
            playlist_files.append(('M3U', m3u_file))
        
        # Look for .pls files  
        for pls_file in self.playlists_path.glob("*.pls"):
            playlist_files.append(('PLS', pls_file))
        
        # Look for .json playlist files (our custom format)
        for json_file in self.playlists_path.glob("*.json"):
            playlist_files.append(('JSON', json_file))
        
        # Add to tree
        for idx, (playlist_type, file_path) in enumerate(playlist_files, 1):
            try:
                if playlist_type == 'JSON':
                    # Count songs in JSON playlist
                    with open(file_path, 'r') as f:
                        data = json.load(f)
                        song_count = len(data.get('songs', []))
                elif playlist_type == 'M3U':
                    # Count lines in M3U file (excluding #EXTM3U)
                    with open(file_path, 'r') as f:
                        lines = [line.strip() for line in f if line.strip() and not line.startswith('#')]
                        song_count = len(lines)
                elif playlist_type == 'PLS':
                    # Count File entries in PLS file
                    with open(file_path, 'r') as f:
                        content = f.read()
                        song_count = content.count('File')
                else:
                    song_count = 0
                
                tree.insert('', tk.END, text=idx, 
                          values=(file_path.stem, playlist_type, song_count, str(file_path)))
                          
            except Exception as e:
                print(f"Error loading playlist {file_path}: {e}")
    
    def load_playlist_to_library(self, playlist_path):
        """Load a playlist and filter the library to show only those songs"""
        playlist_path = Path(playlist_path)
        playlist_songs = set()
        
        try:
            if playlist_path.suffix.lower() == '.json':
                # Load JSON playlist
                with open(playlist_path, 'r') as f:
                    data = json.load(f)
                    for song in data.get('songs', []):
                        playlist_songs.add(song.get('relative_path', ''))
                        
            elif playlist_path.suffix.lower() == '.m3u':
                # Load M3U playlist
                with open(playlist_path, 'r') as f:
                    for line in f:
                        line = line.strip()
                        if line and not line.startswith('#'):
                            # Convert absolute path to relative if needed
                            line_path = Path(line)
                            if line_path.is_absolute():
                                try:
                                    rel_path = str(line_path.relative_to(Path(self.music_root)))
                                    playlist_songs.add(rel_path)
                                except ValueError:
                                    # Path is not relative to music root
                                    pass
                            else:
                                playlist_songs.add(line)
                                
            elif playlist_path.suffix.lower() == '.pls':
                # Load PLS playlist
                with open(playlist_path, 'r') as f:
                    for line in f:
                        line = line.strip()
                        if line.startswith('File'):
                            file_path = line.split('=', 1)[1]
                            line_path = Path(file_path)
                            if line_path.is_absolute():
                                try:
                                    rel_path = str(line_path.relative_to(Path(self.music_root)))
                                    playlist_songs.add(rel_path)
                                except ValueError:
                                    pass
                            else:
                                playlist_songs.add(file_path)
            
            # Filter library to show only playlist songs
            self.filter_library_to_playlist(playlist_songs)
            
            # Show status
            self.now_playing_label.config(text=f"♪ Loaded playlist: {playlist_path.stem} ({len(playlist_songs)} songs)")
            
        except Exception as e:
            messagebox.showerror("Error", f"Failed to load playlist: {str(e)}")
    
    def filter_library_to_playlist(self, playlist_songs):
        """Filter the library tree to show only songs in the playlist"""
        # Clear current selection
        self.library_tree.selection_remove(self.library_tree.get_children())
        
        # Select and show only playlist songs
        for item in self.library_tree.get_children():
            item_data = self.library_tree.item(item)
            song_id = item_data['text']
            
            # Get relative path from database
            self.cursor.execute("SELECT relative_path FROM songs WHERE id = ?", (song_id,))
            row = self.cursor.fetchone()
            if row and row[0] in playlist_songs:
                self.library_tree.selection_add(item)
        
        # Update selection count
        self.update_selection_count()
        
    def select_root(self):
        """Select the music root directory"""
        directory = filedialog.askdirectory(title="Select Music Root Directory",
                                            initialdir=self.last_root_dir or None)
        if directory:
            self.set_root(directory)

    def set_root(self, directory, show_messages=True):
        """Set the music root directory and load its database"""
        self.music_root = directory
        self.last_root_dir = directory
        self.add_recent_root(directory)
        self.root_label.config(text=directory)
        self.save_config()
        self.load_database()
        self.update_library_list()

        if not show_messages:
            return

        # Check if database has songs
        self.cursor.execute("SELECT COUNT(*) FROM songs")
        count = self.cursor.fetchone()[0]

        if count > 0:
            messagebox.showinfo("Database Loaded",
                              f"Loaded existing database with {count} songs.\n"
                              "Your tags and data have been preserved!")
        else:
            messagebox.showinfo("New Database",
                              "New database created. Click 'Scan Directory' to add songs.")

    def add_recent_root(self, directory):
        """Move a root to the front of the recent roots list"""
        if not directory:
            return
        if directory in self.recent_roots:
            self.recent_roots.remove(directory)
        self.recent_roots.insert(0, directory)
        self.recent_roots = self.recent_roots[:20]

    def show_recent_roots_menu(self):
        """Show a menu of previously selected music roots"""
        existing_roots = [path for path in self.recent_roots if os.path.isdir(path)]
        if existing_roots != self.recent_roots:
            self.recent_roots = existing_roots
            self.save_config()

        self.recent_roots_menu.delete(0, tk.END)
        if self.recent_roots:
            for path in self.recent_roots:
                self.recent_roots_menu.add_command(
                    label=path,
                    command=lambda p=path: self.select_recent_root(p))
        else:
            self.recent_roots_menu.add_command(label="No recent roots",
                                               state=tk.DISABLED)

        x = self.recent_roots_button.winfo_rootx()
        y = self.recent_roots_button.winfo_rooty() + self.recent_roots_button.winfo_height()
        try:
            self.recent_roots_menu.tk_popup(x, y)
        finally:
            self.recent_roots_menu.grab_release()

    def select_recent_root(self, directory):
        """Select a music root from the recent roots menu"""
        if not os.path.isdir(directory):
            messagebox.showerror("Error",
                                 f"Directory no longer exists:\n{directory}")
            if directory in self.recent_roots:
                self.recent_roots.remove(directory)
                self.save_config()
            return
        self.set_root(directory, show_messages=False)

    def show_recent_roots_dialog(self):
        """Show a dialog to choose from previously selected music roots"""
        existing_roots = [p for p in self.recent_roots if os.path.isdir(p)]
        if existing_roots != self.recent_roots:
            self.recent_roots = existing_roots
            self.save_config()

        dialog = tk.Toplevel(self.root)
        dialog.title("Select Previous Music Root")
        dialog.geometry("700x360")
        dialog.transient(self.root)
        try:
            dialog.grab_set()
        except tk.TclError:
            pass
        dialog.configure(bg=self.colors['bg'])

        dialog.update_idletasks()
        x = (dialog.winfo_screenwidth() // 2) - (dialog.winfo_width() // 2)
        y = (dialog.winfo_screenheight() // 2) - (dialog.winfo_height() // 2)
        dialog.geometry(f"+{x}+{y}")

        ttk.Label(dialog, text="Select a previous music root",
                  font=('TkDefaultFont', 11, 'bold')).pack(pady=(14, 8))

        list_frame = ttk.Frame(dialog)
        list_frame.pack(fill=tk.BOTH, expand=True, padx=14, pady=(0, 8))

        scrollbar = ttk.Scrollbar(list_frame, orient=tk.VERTICAL)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

        listbox = tk.Listbox(list_frame, exportselection=False, activestyle='none',
                             bg=self.colors['entry_bg'],
                             fg=self.colors['fg'],
                             selectbackground=self.colors['accent'],
                             selectforeground=self.colors['select_fg'],
                             highlightthickness=1,
                             highlightbackground=self.colors['border'],
                             highlightcolor=self.colors['accent'],
                             yscrollcommand=scrollbar.set)
        listbox.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.config(command=listbox.yview)

        if not self.recent_roots:
            listbox.insert(tk.END, "No previous music roots")
            listbox.itemconfig(0, foreground=self.colors['accent'])
        else:
            for path in self.recent_roots:
                label = path
                if path == self.music_root:
                    label = f"{path}  (current)"
                listbox.insert(tk.END, label)

        def apply_selection(event=None):
            selection = listbox.curselection()
            if not selection or not self.recent_roots:
                return "break"
            path = self.recent_roots[selection[0]]
            dialog.destroy()
            self.select_recent_root(path)
            return "break"

        listbox.bind('<Return>', apply_selection)
        listbox.bind('<KP_Enter>', apply_selection)
        listbox.bind('<Double-Button-1>', apply_selection)
        listbox.bind('<Escape>', lambda e: dialog.destroy())
        dialog.bind('<Escape>', lambda e: dialog.destroy())

        ttk.Button(dialog, text="Close", command=dialog.destroy, width=15).pack(pady=(0, 12))

        if self.recent_roots:
            index = 0
            if self.music_root in self.recent_roots:
                index = self.recent_roots.index(self.music_root)
            listbox.selection_set(index)
            listbox.activate(index)
            listbox.see(index)
        listbox.focus_set()

    def extract_metadata(self, file_path):
        """Extract artist and album tags from an audio file."""
        artist = ""
        album = ""

        if not MUTAGEN_AVAILABLE:
            return artist, album

        try:
            audio_file = MutagenFile(file_path)
            if audio_file is not None:
                suffix = file_path.suffix.lower()
                # Extract artist and album based on file type
                if suffix == '.mp3':
                    if hasattr(audio_file, 'tags') and audio_file.tags:
                        artist = str(audio_file.tags.get('TPE1', [''])[0])
                        album = str(audio_file.tags.get('TALB', [''])[0])
                elif suffix == '.flac':
                    if hasattr(audio_file, 'tags') and audio_file.tags:
                        artist = audio_file.tags.get('ARTIST', [''])[0]
                        album = audio_file.tags.get('ALBUM', [''])[0]
                elif suffix in ['.ogg', '.oga']:
                    if hasattr(audio_file, 'tags') and audio_file.tags:
                        artist = audio_file.tags.get('ARTIST', [''])[0]
                        album = audio_file.tags.get('ALBUM', [''])[0]
                elif suffix in ['.m4a', '.mp4']:
                    if hasattr(audio_file, 'tags') and audio_file.tags:
                        artist = audio_file.tags.get('\xa9ART', [''])[0]
                        album = audio_file.tags.get('\xa9alb', [''])[0]
                else:
                    try:
                        easy_audio = EasyID3(file_path)
                        artist = easy_audio.get('artist', [''])[0]
                        album = easy_audio.get('album', [''])[0]
                    except Exception:
                        pass
        except Exception:
            pass  # Skip files with read errors

        return artist, album

    def add_files(self):
        """Add individually selected audio files from within the music root."""
        if not self.music_root:
            messagebox.showerror("Error", "Please select a music root directory first")
            return

        if not os.path.exists(self.music_root):
            messagebox.showerror("Error", "Music root directory does not exist")
            return

        music_root_path = Path(self.music_root).resolve()
        audio_extensions = {'.mp3', '.wav', '.flac', '.m4a', '.ogg', '.aac', '.wma'}

        selected_files = filedialog.askopenfilenames(
            title="Select Audio Files to Add",
            initialdir=self.music_root,
            filetypes=[
                ("Audio Files", "*.mp3 *.wav *.flac *.m4a *.ogg *.aac *.wma"),
                ("All Files", "*.*")
            ]
        )

        if not selected_files:
            return

        added_count = 0
        updated_count = 0
        skipped_count = 0
        outside_root = []
        invalid_files = []

        for filename in selected_files:
            file_path = Path(filename).resolve()

            # Only allow files inside the current music root and its sub-directories
            try:
                relative_path = str(file_path.relative_to(music_root_path))
            except ValueError:
                outside_root.append(str(file_path))
                skipped_count += 1
                continue

            if not file_path.is_file():
                invalid_files.append(str(file_path))
                skipped_count += 1
                continue

            if file_path.suffix.lower() not in audio_extensions:
                invalid_files.append(str(file_path))
                skipped_count += 1
                continue

            file_name = file_path.name
            mtime = file_path.stat().st_mtime
            artist, album = self.extract_metadata(file_path)

            self.cursor.execute(
                "SELECT id, last_modified, tags FROM songs WHERE relative_path = ?",
                (relative_path,)
            )
            existing = self.cursor.fetchone()

            if existing:
                song_id, existing_mtime, existing_tags = existing
                if mtime > (existing_mtime or 0):
                    self.cursor.execute(
                        "UPDATE songs SET filename = ?, tags = ?, artist = ?, album = ?, last_modified = ? WHERE id = ?",
                        (file_name, existing_tags, artist, album, mtime, song_id)
                    )
                    updated_count += 1
                else:
                    skipped_count += 1
            else:
                self.cursor.execute(
                    "INSERT INTO songs (relative_path, filename, tags, artist, album, last_modified) VALUES (?, ?, ?, ?, ?, ?)",
                    (relative_path, file_name, "", artist, album, mtime)
                )
                added_count += 1

        self.conn.commit()
        self.update_library_list()

        summary_msg = f"Add Files Complete:\nAdded {added_count} new files.\n" \
                      f"Updated {updated_count} existing files.\n" \
                      f"Skipped {skipped_count} files."

        if outside_root:
            summary_msg += "\n\nSkipped files outside the music root:"
            for path in outside_root[:10]:
                summary_msg += f"\n  {path}"
            if len(outside_root) > 10:
                summary_msg += f"\n  ... and {len(outside_root) - 10} more"

        if invalid_files:
            summary_msg += "\n\nSkipped non-audio or missing files:"
            for path in invalid_files[:10]:
                summary_msg += f"\n  {path}"
            if len(invalid_files) > 10:
                summary_msg += f"\n  ... and {len(invalid_files) - 10} more"

        messagebox.showinfo("Add Files Summary", summary_msg)

    def scan_directory(self):
        """
        Scans the music directory for new, updated, and deleted audio files.
        It updates the database incrementally rather than rescanning everything.
        """
        if not self.music_root:
            messagebox.showerror("Error", "Please select a music root directory first")
            return

        if not os.path.exists(self.music_root):
            messagebox.showerror("Error", "Music root directory does not exist")
            return

        music_root_path = Path(self.music_root)
        audio_extensions = {'.mp3', '.wav', '.flac', '.m4a', '.ogg', '.aac', '.wma'}

        # --- 1. Fetch existing songs from DB ---
        # Map relative_path to (id, last_modified, tags) for efficient lookups and updates
        self.cursor.execute("SELECT id, relative_path, last_modified, tags FROM songs")
        # Use a dictionary for O(1) lookups
        db_songs = {row[1]: {'id': row[0], 'mtime': row[2], 'tags': row[3]} for row in self.cursor.fetchall()}
        
        # Keep track of files found on disk to identify deletions later
        files_on_disk_relative_paths = set()

        # --- 2. First pass: Collect all audio files for total count and identify new/updated ---
        all_disk_files = []
        for file_path in music_root_path.rglob('*'):
            if file_path.suffix.lower() in audio_extensions:
                all_disk_files.append(file_path)
        
        total_disk_files = len(all_disk_files)
        
        if total_disk_files == 0 and not db_songs:
            messagebox.showinfo("No Files", "No audio files found in the selected directory and database is empty.")
            return
        
        # --- Create progress dialog ---
        progress_dialog = tk.Toplevel(self.root)
        progress_dialog.title("Scanning Directory")
        progress_dialog.geometry("500x150")
        progress_dialog.transient(self.root)
        progress_dialog.grab_set()
        progress_dialog.configure(bg=self.colors['bg'])
        
        progress_dialog.update_idletasks()
        x = (self.root.winfo_screenwidth() // 2) - (progress_dialog.winfo_width() // 2)
        y = (self.root.winfo_screenheight() // 2) - (progress_dialog.winfo_height() // 2)
        progress_dialog.geometry(f"+{x}+{y}")
        
        status_label = ttk.Label(progress_dialog, text="Initializing scan...", 
                                font=('TkDefaultFont', 10, 'bold'))
        status_label.pack(pady=10)
        
        progress_label = ttk.Label(progress_dialog, text="0 / 0")
        progress_label.pack(pady=5)
        
        progress_bar = ttk.Progressbar(progress_dialog, length=400, mode='determinate', maximum=total_disk_files)
        progress_bar.pack(pady=10)
        
        current_file_label = ttk.Label(progress_dialog, text="", wraplength=450)
        current_file_label.pack(pady=5)
        
        added_count = 0
        updated_count = 0
        
        # --- 3. Process files on disk (add new, update existing) ---
        for idx, file_path in enumerate(all_disk_files):
            relative_path = str(file_path.relative_to(music_root_path))
            filename = file_path.name
            mtime = file_path.stat().st_mtime # Get modification time

            files_on_disk_relative_paths.add(relative_path) # Mark as found on disk

            status_label.config(text="Processing audio files...")
            progress_label.config(text=f"{idx + 1} / {total_disk_files}")
            current_file_label.config(text=f"File: {filename}")
            progress_bar['value'] = idx + 1
            progress_dialog.update()

            artist, album = self.extract_metadata(file_path)
            current_tags = "" # Tags are preserved if already in DB, only metadata is updated from file

            if relative_path in db_songs:
                # File exists in DB, check if updated
                db_entry = db_songs[relative_path]
                current_tags = db_entry['tags'] # Preserve existing tags
                if mtime > (db_entry['mtime'] or 0):
                    # File was modified, update its metadata
                    self.cursor.execute(
                        "UPDATE songs SET filename = ?, tags = ?, artist = ?, album = ?, last_modified = ? WHERE id = ?",
                        (filename, current_tags, artist, album, mtime, db_entry['id'])
                    )
                    updated_count += 1
                # Remove from db_songs so remaining entries are deletions
                del db_songs[relative_path]
            else:
                # New file, insert into DB
                self.cursor.execute(
                    "INSERT INTO songs (relative_path, filename, tags, artist, album, last_modified) VALUES (?, ?, ?, ?, ?, ?)",
                    (relative_path, filename, current_tags, artist, album, mtime)
                )
                added_count += 1
        
        # --- 4. Identify and remove deleted files ---
        deleted_count = 0
        if db_songs: # If db_songs is not empty, it contains files not found on disk
            status_label.config(text="Removing deleted files...")
            total_deleted = len(db_songs)
            
            # Temporarily change progress bar max for deletion phase
            progress_bar.config(maximum=total_deleted, value=0) 
            progress_label.config(text=f"0 / {total_deleted}")
            
            for idx, (relative_path, db_entry) in enumerate(db_songs.items()):
                self.cursor.execute("DELETE FROM songs WHERE id = ?", (db_entry['id'],))
                deleted_count += 1

                progress_label.config(text=f"{idx + 1} / {total_deleted}")
                current_file_label.config(text=f"Deleting: {relative_path}")
                progress_bar['value'] = idx + 1
                progress_dialog.update()

        self.conn.commit()
        progress_dialog.destroy()
        self.update_library_list()

        summary_msg = f"Scan Complete:\nAdded {added_count} new files.\n" \
                      f"Updated {updated_count} existing files.\n" \
                      f"Removed {deleted_count} deleted files."
        messagebox.showinfo("Scan Summary", summary_msg)
        
    @staticmethod
    def matches_path_filter(relative_path, path_filter):
        """Check whether a song's path matches the path filter.

        Plain text is matched as a case-insensitive substring. Wildcards
        (*, ? and [seq]) use glob matching. Patterns can match any part of
        the path, so a directory pattern also matches songs in it.
        """
        pattern = path_filter.replace('\\', '/').strip().strip('/').lower()
        if not pattern:
            return True

        relative_path = relative_path.replace('\\', '/').strip('/')
        segments = [part for part in relative_path.split('/') if part]

        # Try every contiguous slice of the path so a pattern can start at
        # any directory, not just the music root.
        candidates = set()
        for start in range(len(segments)):
            for end in range(start + 1, len(segments) + 1):
                candidates.add('/'.join(segments[start:end]).lower())
        if len(segments) <= 1:
            candidates.add('(root)')

        if not any(ch in pattern for ch in '*?['):
            return any(pattern in candidate for candidate in candidates)

        return any(fnmatch.fnmatchcase(candidate, pattern)
                   for candidate in candidates)

    def update_library_list(self):
        """Update the library list based on search filters"""
        if not self.conn:
            return
            
        self.library_tree.delete(*self.library_tree.get_children())
        
        search_term = self.search_var.get().lower()
        tag_filter = self.tag_filter_var.get().lower()
        artist_filter = self.artist_filter_var.get().lower()
        album_filter = self.album_filter_var.get().lower()
        path_filter = self.path_filter_var.get().lower()
        show_duplicates = self.show_duplicates_var.get()
        
        query = "SELECT id, filename, relative_path, artist, album, tags FROM songs"
        params = []
        conditions = []

        if show_duplicates:
            conditions.append("filename IN (SELECT filename FROM songs GROUP BY filename HAVING COUNT(*) > 1)")

        # If path filter is used, only apply path filter
        if not path_filter:
            # Otherwise apply all other filters
            if search_term:
                conditions.append("LOWER(filename) LIKE ?")
                params.append(f"%{search_term}%")
            if tag_filter:
                for tag in tag_filter.split(','):
                    tag = tag.strip()
                    if tag:
                        conditions.append("LOWER(tags) LIKE ?")
                        params.append(f"%{tag}%")
            if artist_filter:
                conditions.append("LOWER(artist) LIKE ?")
                params.append(f"%{artist_filter}%")
            if album_filter:
                conditions.append("LOWER(album) LIKE ?")
                params.append(f"%{album_filter}%")
        
        if conditions:
            query += " WHERE " + " AND ".join(conditions)
            
        self.cursor.execute(query, params)
        rows = self.cursor.fetchall()

        if path_filter:
            rows = [row for row in rows
                    if self.matches_path_filter(row[2], path_filter)]
        
        for row in rows:
            song_id, filename, relative_path, artist, album, tags = row
            # Extract parent directory path without filename
            parent_path = str(Path(relative_path).parent)
            # Show "." for files in root directory
            if parent_path == '.':
                parent_path = '(root)'
            self.library_tree.insert('', tk.END, text=song_id, 
                            values=(filename, parent_path, artist or '', album or '', tags or ''))
        
        if show_duplicates:
            self.sort_column('Filename', False)
        
        # Re-apply sorting
        if self.sort_column_name:
            self.sort_column(self.sort_column_name, self.sort_reverse)
            
        self.update_selection_count()
            
    def edit_tags(self, event):
        """Load selected song tags for editing"""
        selection = self.library_tree.selection()
        if selection:
            self.bulk_edit_ids = [self.library_tree.item(item)['text'] for item in selection]
            item = self.library_tree.item(selection[0])
            song_id = item['text']
            tags = item['values'][4]
            self.tag_edit_var.set(tags)
            self.current_edit_id = song_id
            self.root.after(10, lambda: self.tag_entry.focus_set() and self.tag_entry.select_range(0, tk.END))
    
    def show_context_menu(self, event):
        """Show context menu on right-click"""
        # Select the item under the cursor
        item = self.library_tree.identify_row(event.y)
        if item:
            self.library_tree.selection_set(item)
            
            # Check if it's an MP3 file to enable/disable ID3 editing
            item_data = self.library_tree.item(item)
            filename = item_data['values'][0]
            is_mp3 = filename.lower().endswith('.mp3')
            
            # Update menu state
            if is_mp3 and MUTAGEN_AVAILABLE:
                self.context_menu.entryconfig("Edit ID3 Metadata", state="normal")
            else:
                self.context_menu.entryconfig("Edit ID3 Metadata", state="disabled")
            
            self.context_menu.post(event.x_root, event.y_root)
    
    def rename_file(self):
        """Rename the selected file"""
        selection = self.library_tree.selection()
        if not selection:
            return
        
        item = self.library_tree.item(selection[0])
        song_id = item['text']
        current_filename = item['values'][0]
        
        # Get the file info from database
        self.cursor.execute("SELECT relative_path, filename FROM songs WHERE id = ?", (song_id,))
        row = self.cursor.fetchone()
        if not row:
            messagebox.showerror("Error", "Song not found in database")
            return
        
        relative_path, db_filename = row
        file_path = Path(self.music_root) / relative_path
        
        if not file_path.exists():
            messagebox.showerror("Error", f"File not found: {file_path}")
            return
        
        # Create dialog for new filename with dark theme
        dialog = tk.Toplevel(self.root)
        dialog.title("Rename File")
        dialog.geometry("500x150")
        dialog.transient(self.root)
        dialog.grab_set()
        dialog.configure(bg=self.colors['bg'])
        
        # Center the dialog
        dialog.update_idletasks()
        x = (dialog.winfo_screenwidth() // 2) - (dialog.winfo_width() // 2)
        y = (dialog.winfo_screenheight() // 2) - (dialog.winfo_height() // 2)
        dialog.geometry(f"+{x}+{y}")
        
        ttk.Label(dialog, text="Current filename:", padding="10").pack()
        ttk.Label(dialog, text=current_filename, font=('TkDefaultFont', 10, 'bold')).pack()
        
        ttk.Label(dialog, text="New filename:", padding="10").pack()
        new_name_var = tk.StringVar(value=current_filename)
        entry = ttk.Entry(dialog, textvariable=new_name_var, width=60)
        entry.pack(padx=10, pady=5)
        entry.select_range(0, tk.END)
        entry.focus_set()
        
        button_frame = ttk.Frame(dialog)
        button_frame.pack(pady=10)
        
        def do_rename():
            new_filename = new_name_var.get().strip()
            if not new_filename:
                messagebox.showerror("Error", "Filename cannot be empty")
                return
            
            if new_filename == current_filename:
                dialog.destroy()
                return
            
            # Check if file extension is preserved
            old_ext = file_path.suffix
            new_path = file_path.parent / new_filename
            
            if new_path.suffix.lower() != old_ext.lower():
                if not messagebox.askyesno("Confirm", 
                    f"Warning: File extension changed from '{old_ext}' to '{new_path.suffix}'.\n"
                    "This may make the file unplayable. Continue?"):
                    return
            
            # Check if target exists
            if new_path.exists():
                messagebox.showerror("Error", f"A file named '{new_filename}' already exists")
                return
            
            try:
                # Rename the actual file
                file_path.rename(new_path)
                
                # Update database
                new_relative_path = str(new_path.relative_to(Path(self.music_root)))
                self.cursor.execute(
                    "UPDATE songs SET relative_path = ?, filename = ? WHERE id = ?",
                    (new_relative_path, new_filename, song_id)
                )
                self.conn.commit()
                
                # Update the display
                self.update_library_list()
                dialog.destroy()
                
            except Exception as e:
                messagebox.showerror("Error", f"Failed to rename file: {str(e)}")
        
        ttk.Button(button_frame, text="Rename", command=do_rename).pack(side=tk.LEFT, padx=5)
        ttk.Button(button_frame, text="Cancel", command=dialog.destroy).pack(side=tk.LEFT, padx=5)
        
        # Bind Enter key to rename
        entry.bind('<Return>', lambda e: do_rename())
        dialog.bind('<Escape>', lambda e: dialog.destroy())
    
    def edit_id3_metadata(self):
        """Edit ID3 metadata for the selected MP3 file"""
        if not MUTAGEN_AVAILABLE:
            messagebox.showerror("Error", "Mutagen library not installed.\n"
                               "Install it with: pip install mutagen")
            return
        
        selection = self.library_tree.selection()
        if not selection:
            return
        
        item = self.library_tree.item(selection[0])
        song_id = item['text']
        current_filename = item['values'][0]
        
        # Verify it's an MP3 file
        if not current_filename.lower().endswith('.mp3'):
            messagebox.showerror("Error", "ID3 metadata editing is only available for MP3 files")
            return
        
        # Get the file path from database
        self.cursor.execute("SELECT relative_path FROM songs WHERE id = ?", (song_id,))
        row = self.cursor.fetchone()
        if not row:
            messagebox.showerror("Error", "Song not found in database")
            return
        
        file_path = Path(self.music_root) / row[0]
        
        if not file_path.exists():
            messagebox.showerror("Error", f"File not found: {file_path}")
            return
        
        try:
            # Load the MP3 file
            audio = MP3(file_path, ID3=ID3)
            
            # Add ID3 tag if it doesn't exist
            if audio.tags is None:
                audio.add_tags()
            
            # Get current values
            current_values = {
                'title': str(audio.tags.get('TIT2', [''])[0]) if 'TIT2' in audio.tags else '',
                'artist': str(audio.tags.get('TPE1', [''])[0]) if 'TPE1' in audio.tags else '',
                'album': str(audio.tags.get('TALB', [''])[0]) if 'TALB' in audio.tags else '',
                'year': str(audio.tags.get('TDRC', [''])[0]) if 'TDRC' in audio.tags else '',
                'track': str(audio.tags.get('TRCK', [''])[0]) if 'TRCK' in audio.tags else '',
                'genre': str(audio.tags.get('TCON', [''])[0]) if 'TCON' in audio.tags else '',
                'album_artist': str(audio.tags.get('TPE2', [''])[0]) if 'TPE2' in audio.tags else '',
                'comment': str(audio.tags.get('COMM::eng', [''])[0]) if 'COMM::eng' in audio.tags else '',
            }
            
        except Exception as e:
            messagebox.showerror("Error", f"Failed to read ID3 tags: {str(e)}")
            return
        
        # Create dialog for editing metadata
        dialog = tk.Toplevel(self.root)
        dialog.title(f"Edit ID3 Metadata - {current_filename}")
        dialog.geometry("600x450")
        dialog.transient(self.root)
        dialog.grab_set()
        dialog.configure(bg=self.colors['bg'])
        
        # Center the dialog
        dialog.update_idletasks()
        x = (dialog.winfo_screenwidth() // 2) - (dialog.winfo_width() // 2)
        y = (dialog.winfo_screenheight() // 2) - (dialog.winfo_height() // 2)
        dialog.geometry(f"+{x}+{y}")
        
        # Main content frame
        main_frame = ttk.Frame(dialog)
        main_frame.pack(fill="both", expand=True)

        # Create scrollable frame
        canvas = tk.Canvas(main_frame, bg=self.colors['bg'], highlightthickness=0)
        scrollbar = ttk.Scrollbar(main_frame, orient="vertical", command=canvas.yview)
        scrollable_frame = ttk.Frame(canvas)

        scrollable_frame.bind(
            "<Configure>",
            lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
        )

        canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)

        canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        # Title label
        title_label = ttk.Label(scrollable_frame, text=f"Editing: {current_filename}", 
                               font=('TkDefaultFont', 10, 'bold'))
        title_label.grid(row=0, column=0, columnspan=2, pady=10, padx=10, sticky='w')
        
        # Create input fields
        fields = {}
        entries = []
        field_definitions = [
            ('title', 'Title:'),
            ('artist', 'Artist:'),
            ('album', 'Album:'),
            ('album_artist', 'Album Artist:'),
            ('year', 'Year:'),
            ('track', 'Track Number:'),
            ('genre', 'Genre:'),
            ('comment', 'Comment:'),
        ]
        
        for idx, (field_name, field_label) in enumerate(field_definitions, start=1):
            ttk.Label(scrollable_frame, text=field_label).grid(row=idx, column=0, 
                                                               sticky='w', padx=10, pady=5)
            
            if field_name == 'comment':
                # Multi-line text widget for comment
                text_widget = tk.Text(scrollable_frame, width=50, height=4,
                                     bg=self.colors['entry_bg'],
                                     fg=self.colors['fg'],
                                     insertbackground=self.colors['fg'],
                                     highlightthickness=1,
                                     highlightbackground=self.colors['border'],
                                     highlightcolor=self.colors['accent'])
                text_widget.grid(row=idx, column=1, padx=10, pady=5, sticky='ew')
                text_widget.insert('1.0', current_values[field_name])
                fields[field_name] = text_widget
            else:
                var = tk.StringVar(value=current_values[field_name])
                entry = ttk.Entry(scrollable_frame, textvariable=var, width=50)
                entry.grid(row=idx, column=1, padx=10, pady=5, sticky='ew')
                entries.append(entry)
                fields[field_name] = var
        
        scrollable_frame.columnconfigure(1, weight=1)

        # Button frame
        button_frame = ttk.Frame(dialog)
        button_frame.pack(side="bottom", fill="x", pady=10)

        # Center buttons
        button_container = ttk.Frame(button_frame)
        button_container.pack()

        def save_metadata():
            try:
                # Get new values
                new_values = {}
                for field_name, widget in fields.items():
                    if isinstance(widget, tk.Text):
                        new_values[field_name] = widget.get('1.0', 'end-1c').strip()
                    else:
                        new_values[field_name] = widget.get().strip()
                
                # Update ID3 tags
                audio = MP3(file_path, ID3=ID3)
                if audio.tags is None:
                    audio.add_tags()
                
                # Set each field
                if new_values['title']:
                    audio.tags['TIT2'] = TIT2(encoding=3, text=new_values['title'])
                elif 'TIT2' in audio.tags:
                    del audio.tags['TIT2']
                
                if new_values['artist']:
                    audio.tags['TPE1'] = TPE1(encoding=3, text=new_values['artist'])
                elif 'TPE1' in audio.tags:
                    del audio.tags['TPE1']
                
                if new_values['album']:
                    audio.tags['TALB'] = TALB(encoding=3, text=new_values['album'])
                elif 'TALB' in audio.tags:
                    del audio.tags['TALB']
                
                if new_values['year']:
                    audio.tags['TDRC'] = TDRC(encoding=3, text=new_values['year'])
                elif 'TDRC' in audio.tags:
                    del audio.tags['TDRC']
                
                if new_values['track']:
                    audio.tags['TRCK'] = TRCK(encoding=3, text=new_values['track'])
                elif 'TRCK' in audio.tags:
                    del audio.tags['TRCK']
                
                if new_values['genre']:
                    audio.tags['TCON'] = TCON(encoding=3, text=new_values['genre'])
                elif 'TCON' in audio.tags:
                    del audio.tags['TCON']
                
                if new_values['album_artist']:
                    audio.tags['TPE2'] = TPE2(encoding=3, text=new_values['album_artist'])
                elif 'TPE2' in audio.tags:
                    del audio.tags['TPE2']
                
                if new_values['comment']:
                    audio.tags['COMM::eng'] = COMM(encoding=3, lang='eng', 
                                                   desc='', text=new_values['comment'])
                elif 'COMM::eng' in audio.tags:
                    del audio.tags['COMM::eng']
                
                # Save the file
                audio.save()
                
                # Update artist and album in database
                artist_value = new_values['artist'] if new_values['artist'] else None
                album_value = new_values['album'] if new_values['album'] else None
                self.cursor.execute(
                    "UPDATE songs SET artist = ?, album = ? WHERE id = ?",
                    (artist_value, album_value, song_id)
                )
                self.conn.commit()
                
                # Refresh the library list to show updated values
                self.update_library_list()
                dialog.destroy()
                
            except Exception as e:
                messagebox.showerror("Error", f"Failed to save ID3 tags: {str(e)}")
        
        ttk.Button(button_container, text="Save", command=save_metadata, 
                  style='Accent.TButton').pack(side=tk.LEFT, padx=5)
        ttk.Button(button_container, text="Cancel", command=dialog.destroy).pack(side=tk.LEFT, padx=5)

        def save_and_break(event=None):
            save_metadata()
            return "break"

        for entry in entries:
            entry.bind('<Return>', save_and_break)

        # Auto-focus the title field
        def focus_title():
            title_entry = None
            for field_name, widget in fields.items():
                if field_name == 'title' and isinstance(widget, tk.StringVar):
                    # Find the entry widget associated with this StringVar
                    for child in scrollable_frame.winfo_children():
                        if isinstance(child, ttk.Entry) and child.cget('textvariable') == str(widget):
                            title_entry = child
                            break
                    break
            
            if title_entry:
                title_entry.focus_set()
                title_entry.select_range(0, tk.END)
                title_entry.icursor(tk.END)
        
        # Call after dialog is fully rendered
        dialog.after(10, focus_title)

        # Bind Escape key to cancel
        dialog.bind('<Escape>', lambda e: dialog.destroy())
    
    def copy_file_path(self):
        """Copy the full path of the selected file to clipboard"""
        selection = self.library_tree.selection()
        if not selection:
            return
        
        item = self.library_tree.item(selection[0])
        song_id = item['text']
        
        # Get the file path from database
        self.cursor.execute("SELECT relative_path FROM songs WHERE id = ?", (song_id,))
        row = self.cursor.fetchone()
        if not row:
            messagebox.showerror("Error", "Song not found in database")
            return
        
        file_path = Path(self.music_root) / row[0]
        
        if not file_path.exists():
            messagebox.showerror("Error", f"File not found: {file_path}")
            return
        
        # Copy to clipboard
        try:
            self.root.clipboard_clear()
            self.root.clipboard_append(str(file_path))
            self.root.update()  # Keep the clipboard content after window closes
            
            # Show a brief confirmation in the status area
            original_text = self.now_playing_label.cget("text")
            self.now_playing_label.config(text="✓ Path copied to clipboard")
            self.root.after(2000, lambda: self.now_playing_label.config(text=original_text))
            
        except Exception as e:
            messagebox.showerror("Error", f"Failed to copy path: {str(e)}")
    
    def copy_directory_path(self):
        """Copy the full path of the selected file's directory to clipboard"""
        selection = self.library_tree.selection()
        if not selection:
            return
        
        item = self.library_tree.item(selection[0])
        song_id = item['text']
        
        # Get the file path from database
        self.cursor.execute("SELECT relative_path FROM songs WHERE id = ?", (song_id,))
        row = self.cursor.fetchone()
        if not row:
            messagebox.showerror("Error", "Song not found in database")
            return
        
        directory_path = (Path(self.music_root) / row[0]).parent
        
        if not directory_path.exists():
            messagebox.showerror("Error", f"Directory not found: {directory_path}")
            return
        
        # Copy to clipboard
        try:
            self.root.clipboard_clear()
            self.root.clipboard_append(str(directory_path))
            self.root.update()  # Keep the clipboard content after window closes
            
            # Show a brief confirmation in the status area
            original_text = self.now_playing_label.cget("text")
            self.now_playing_label.config(text="✓ Directory path copied to clipboard")
            self.root.after(2000, lambda: self.now_playing_label.config(text=original_text))
            
        except Exception as e:
            messagebox.showerror("Error", f"Failed to copy directory path: {str(e)}")
    
    def show_duplicate_comparison_dialog(self):
        """Show side-by-side folder context for 1-5 selected duplicate files."""
        selected_items = self.library_tree.selection()
        if not selected_items:
            messagebox.showinfo("No Selection", "Please select 1 to 5 files to compare.")
            return
        if len(selected_items) > 5:
            messagebox.showinfo("Too Many Files", "Please select at most 5 files to compare.")
            return

        targets = []
        for item_id in selected_items:
            item = self.library_tree.item(item_id)
            song_id = item['text']
            self.cursor.execute(
                "SELECT relative_path, filename FROM songs WHERE id = ?", (song_id,))
            row = self.cursor.fetchone()
            if not row:
                continue
            relative_path, filename = row
            targets.append({
                'song_id': song_id,
                'filename': filename,
                'path': Path(self.music_root) / relative_path,
            })

        if not targets:
            messagebox.showerror("Error", "Selected songs could not be found in the database.")
            return

        dialog = tk.Toplevel(self.root)
        dialog.title(f"Compare Duplicate Files ({len(targets)})")
        column_width = 300
        width = min(dialog.winfo_screenwidth() - 80,
                    max(420, column_width * len(targets) + 40))
        dialog.geometry(f"{width}x560")
        dialog.transient(self.root)
        dialog.grab_set()
        dialog.configure(bg=self.colors['bg'])
        dialog.resizable(True, True)
        dialog.minsize(420, 360)

        dialog.update_idletasks()
        x = (dialog.winfo_screenwidth() // 2) - (dialog.winfo_width() // 2)
        y = (dialog.winfo_screenheight() // 2) - (dialog.winfo_height() // 2)
        dialog.geometry(f"+{max(0, x)}+{max(0, y)}")

        instruction = ttk.Label(
            dialog,
            text="Compare the folders containing each selected duplicate. "
                 "Use the Delete button under a file to remove it.",
            wraplength=width - 40)
        instruction.pack(pady=(10, 5))

        def resize_instruction(event):
            if event.widget is dialog:
                instruction.configure(wraplength=max(200, event.width - 40))

        dialog.bind('<Configure>', resize_instruction)

        columns_frame = ttk.Frame(dialog)
        columns_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)

        def delete_target(target, column):
            if not messagebox.askyesno(
                    "Confirm Delete",
                    f"Are you sure you want to delete this file?\n\n"
                    f"{target['filename']}\n{target['path']}\n\n"
                    "This action cannot be undone!", parent=dialog):
                return

            try:
                if target['path'].exists():
                    target['path'].unlink()

                self.cursor.execute("DELETE FROM songs WHERE id = ?", (target['song_id'],))
                self.conn.commit()
                self.duration_cache.pop(str(target['song_id']), None)
                self.update_library_list()

                column.destroy()
                if not columns_frame.winfo_children():
                    dialog.destroy()
            except Exception as e:
                messagebox.showerror("Error", f"Failed to delete file: {str(e)}", parent=dialog)

        for target in targets:
            column = ttk.Frame(columns_frame)
            column.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=4)

            parent = target['path'].parent
            try:
                parent_label = str(parent.relative_to(Path(self.music_root)))
            except ValueError:
                parent_label = str(parent)
            if parent_label in ('', '.'):
                parent_label = '(music root)'

            try:
                entries = sorted(parent.iterdir(),
                                 key=lambda p: (not p.is_dir(), p.name.lower()))
            except OSError:
                entries = []

            sibling_count = sum(1 for entry in entries if entry != target['path'])
            sibling_label = f"{sibling_count} sibling{'s' if sibling_count != 1 else ''}"

            header = ttk.Frame(column)
            header.pack(fill=tk.X)
            ttk.Label(header, text=target['filename'],
                      font=('TkDefaultFont', 10, 'bold')).pack(anchor=tk.W)
            ttk.Label(header, text=parent_label,
                      foreground=self.colors['accent']).pack(anchor=tk.W)
            ttk.Label(header, text=sibling_label,
                      foreground=self.colors['accent']).pack(anchor=tk.W)

            try:
                stat = target['path'].stat()
                details = (f"{stat.st_size / (1024 * 1024):.2f} MB  -  "
                           f"{datetime.fromtimestamp(stat.st_mtime):%Y-%m-%d %H:%M}")
            except OSError:
                details = "File not found on disk"
            ttk.Label(header, text=details,
                      foreground=self.colors['accent']).pack(anchor=tk.W)

            list_frame = ttk.Frame(column)
            list_frame.pack(fill=tk.BOTH, expand=True, pady=5)
            scrollbar = ttk.Scrollbar(list_frame, orient=tk.VERTICAL)
            scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
            listbox = tk.Listbox(list_frame,
                                 yscrollcommand=scrollbar.set,
                                 bg=self.colors['entry_bg'],
                                 fg=self.colors['fg'],
                                 selectbackground=self.colors['accent'],
                                 selectforeground=self.colors['select_fg'],
                                 borderwidth=1,
                                 relief='solid',
                                 exportselection=False)
            listbox.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
            scrollbar.config(command=listbox.yview)

            highlight_index = None
            for entry in entries:
                is_dir = entry.is_dir()
                listbox.insert(tk.END, entry.name + ('/' if is_dir else ''))
                if not is_dir and entry.name == target['filename']:
                    highlight_index = listbox.size() - 1

            if highlight_index is not None:
                listbox.itemconfig(highlight_index,
                                   background=self.colors['accent'],
                                   foreground=self.colors['select_fg'])
                listbox.see(highlight_index)
            elif not entries:
                listbox.insert(tk.END, '(folder is empty or unavailable)')
                listbox.itemconfig(0, foreground=self.colors['accent'])

            ttk.Button(column, text="Delete This File",
                       command=lambda t=target, c=column: delete_target(t, c)).pack(
                           fill=tk.X, pady=(0, 4))

        ttk.Button(dialog, text="Close", command=dialog.destroy).pack(pady=(0, 10))
        dialog.bind('<Escape>', lambda e: dialog.destroy())

    def delete_file(self):
        """Delete the selected file"""
        selection = self.library_tree.selection()
        if not selection:
            return
        
        item = self.library_tree.item(selection[0])
        song_id = item['text']
        filename = item['values'][0]
        
        # Get the file path from database
        self.cursor.execute("SELECT relative_path FROM songs WHERE id = ?", (song_id,))
        row = self.cursor.fetchone()
        if not row:
            messagebox.showerror("Error", "Song not found in database")
            return
        
        file_path = Path(self.music_root) / row[0]
        
        # Confirm deletion
        if not messagebox.askyesno("Confirm Delete", 
                                   f"Are you sure you want to delete this file?\n\n{filename}\n\n"
                                   "This action cannot be undone!"):
            return
        
        try:
            # Delete the file
            if file_path.exists():
                file_path.unlink()
            
            # Remove from database
            self.cursor.execute("DELETE FROM songs WHERE id = ?", (song_id,))
            self.conn.commit()
            
            # Update the display
            self.update_library_list()
            # messagebox.showinfo("Success", f"File deleted: {filename}")
            
        except Exception as e:
            messagebox.showerror("Error", f"Failed to delete file: {str(e)}")
            
    def get_existing_tags(self):
        """Get all existing tags from the database"""
        if not self.conn:
            return []
        
        try:
            self.cursor.execute("SELECT tags FROM songs WHERE tags IS NOT NULL AND tags != ''")
            all_tags = set()
            for row in self.cursor.fetchall():
                if row[0]:
                    # Split tags by comma and clean them
                    tags = [tag.strip() for tag in row[0].split(',') if tag.strip()]
                    all_tags.update(tags)
            return sorted(list(all_tags))
        except:
            return []
    
    def update_tags(self):
        """Update tags for selected song(s)"""
        new_tags = self.tag_edit_var.get()
        
        bulk_ids = getattr(self, 'bulk_edit_ids', None)
        if bulk_ids and len(bulk_ids) > 1:
            for song_id in bulk_ids:
                self.cursor.execute("UPDATE songs SET tags = ? WHERE id = ?", (new_tags, song_id))
            self.conn.commit()
            self.bulk_edit_ids = None
            self.current_edit_id = None
            self.update_library_list()
            return
        
        if not hasattr(self, 'current_edit_id') or self.current_edit_id is None:
            selection = self.library_tree.selection()
            if not selection:
                messagebox.showwarning("Warning", "Please select a song first")
                return
            item = self.library_tree.item(selection[0])
            self.current_edit_id = item['text']
            
        self.cursor.execute("UPDATE songs SET tags = ? WHERE id = ?", 
                           (new_tags, self.current_edit_id))
        self.conn.commit()
        
        updated_song_id = self.current_edit_id
        
        self.update_library_list()
        
        for item in self.library_tree.get_children():
            item_data = self.library_tree.item(item)
            if item_data['text'] == str(updated_song_id):
                self.library_tree.selection_set(item)
                self.library_tree.see(item)
                break
            
    def on_tag_entry_change(self, *args):
        """Handle changes in the tag entry field"""
        current_text = self.tag_edit_var.get()
        
        if not current_text:
            self.hide_autocomplete()
            return
        
        # Get current cursor position to find the tag being edited
        cursor_pos = self.tag_entry.index(tk.INSERT)
        
        # Find the start of the current tag (go back to find comma or start)
        text_before_cursor = current_text[:cursor_pos]
        last_comma = text_before_cursor.rfind(',')
        
        if last_comma >= 0:
            current_tag_start = last_comma + 1
            current_tag = text_before_cursor[current_tag_start:].strip()
        else:
            current_tag = text_before_cursor.strip()
        
        if not current_tag:
            self.hide_autocomplete()
            return
        
        # Get matching tags
        all_tags = self.get_existing_tags()
        matching_tags = [tag for tag in all_tags if current_tag.lower() in tag.lower()]
        
        if matching_tags:
            self.show_autocomplete(matching_tags)
        else:
            self.hide_autocomplete()
    
    def show_autocomplete(self, tags):
        """Show autocomplete panel with matching tags"""
        # Clear existing suggestions
        self.autocomplete_listbox.delete(0, tk.END)
        
        # Add matching tags
        for tag in tags[:10]:  # Limit to 10 suggestions
            self.autocomplete_listbox.insert(tk.END, tag)
        
        # Calculate listbox height (max 6 items, but fewer if less matches)
        listbox_height = min(6, len(tags))
        self.autocomplete_listbox.config(height=listbox_height)
        
        # Show autocomplete frame at the bottom of the parent (below songs list)
        self.autocomplete_frame.pack(fill=tk.X, side=tk.BOTTOM)
        
        # Select first item
        if tags:
            self.autocomplete_listbox.selection_set(0)
            self.autocomplete_listbox.see(0)
    
    def hide_autocomplete(self, *args):
        """Hide autocomplete panel"""
        self.autocomplete_frame.pack_forget()
    
    def on_tag_key_release(self, event):
        """Handle key release events in tag entry"""
        # Don't process navigation keys
        if event.keysym in ['Up', 'Down', 'Return', 'Escape', 'Tab']:
            return
        
        # Update suggestions
        self.on_tag_entry_change()
    
    def on_tag_enter(self, event):
        """Handle Enter key in tag entry"""
        if self.autocomplete_frame.winfo_ismapped():
            # If suggestions are visible, apply the selected one
            selection = self.autocomplete_listbox.curselection()
            if selection:
                self.apply_autocomplete_suggestion(self.autocomplete_listbox.get(selection[0]))
            else:
                self.hide_autocomplete()
        else:
            # If no suggestions visible, hide them just in case
            self.hide_autocomplete()
        return "break"  # Prevent default behavior
    
    def on_tag_entry_focus_out(self, event):
        """Handle focus out event for tag entry"""
        # Hide suggestions when focus is lost (with a small delay to allow clicking on listbox)
        self.root.after(200, self.hide_autocomplete)
    
    def select_autocomplete_suggestion(self, direction):
        """Select next/previous suggestion in autocomplete listbox"""
        if not self.autocomplete_frame.winfo_ismapped():
            return
        
        selection = self.autocomplete_listbox.curselection()
        if selection:
            current_index = selection[0]
            new_index = current_index + direction
            
            if 0 <= new_index < self.autocomplete_listbox.size():
                self.autocomplete_listbox.selection_clear(0, tk.END)
                self.autocomplete_listbox.selection_set(new_index)
                self.autocomplete_listbox.see(new_index)
        elif direction > 0 and self.autocomplete_listbox.size() > 0:
            # Select first item if going down and nothing is selected
            self.autocomplete_listbox.selection_set(0)
            self.autocomplete_listbox.see(0)
    
    def on_autocomplete_listbox_select(self, event):
        """Handle selection in autocomplete listbox"""
        selection = self.autocomplete_listbox.curselection()
        if selection:
            self.apply_autocomplete_suggestion(self.autocomplete_listbox.get(selection[0]))
    
    def on_autocomplete_listbox_double_click(self, event):
        """Handle double click in autocomplete listbox"""
        selection = self.autocomplete_listbox.curselection()
        if selection:
            self.apply_autocomplete_suggestion(self.autocomplete_listbox.get(selection[0]))
    
    def apply_autocomplete_suggestion(self, selected_tag):
        """Apply selected tag suggestion"""
        current_text = self.tag_edit_var.get()
        cursor_pos = self.tag_entry.index(tk.INSERT)
        
        # Find the start of the current tag
        text_before_cursor = current_text[:cursor_pos]
        last_comma = text_before_cursor.rfind(',')
        
        if last_comma >= 0:
            # Replace the current tag
            new_text = (current_text[:last_comma + 1] + ' ' + selected_tag + 
                       current_text[cursor_pos:])
        else:
            # Replace the entire text
            new_text = selected_tag + current_text[cursor_pos:]
        
        # Update the entry field
        self.tag_edit_var.set(new_text.strip())
        
        # Position cursor after the inserted tag
        new_cursor_pos = len(new_text.strip()) - len(current_text[cursor_pos:])
        self.tag_entry.icursor(new_cursor_pos)
        
        # Hide suggestions immediately
        self.hide_autocomplete()
    
    def bulk_edit_tags_dialog(self):
        """Show dialog for bulk editing tags of selected songs"""
        selected_items = self.library_tree.selection()
        
        if not selected_items:
            messagebox.showwarning("No Selection", "Please select songs to bulk edit tags")
            return
        
        # Create dialog
        dialog = tk.Toplevel(self.root)
        dialog.title(f"Bulk Edit Tags ({len(selected_items)} songs)")
        dialog.geometry("600x400")
        dialog.transient(self.root)
        dialog.grab_set()
        dialog.configure(bg=self.colors['bg'])
        
        # Center the dialog
        dialog.update_idletasks()
        x = (dialog.winfo_screenwidth() // 2) - (dialog.winfo_width() // 2)
        y = (dialog.winfo_screenheight() // 2) - (dialog.winfo_height() // 2)
        dialog.geometry(f"+{x}+{y}")
        
        # Title
        ttk.Label(dialog, text=f"Bulk Edit Tags for {len(selected_items)} songs", 
                 font=('TkDefaultFont', 12, 'bold')).pack(pady=15)
        
        # Main content frame
        main_frame = ttk.Frame(dialog)
        main_frame.pack(fill="both", expand=True, padx=20)
        
        # Tag operation selection
        operation_frame = ttk.LabelFrame(main_frame, text="Tag Operation", padding="10")
        operation_frame.pack(fill=tk.X, pady=10)
        
        operation_var = tk.StringVar(value="add")
        ttk.Radiobutton(operation_frame, text="Add tags", variable=operation_var, 
                       value="add").pack(anchor=tk.W, pady=2)
        ttk.Radiobutton(operation_frame, text="Replace tags", variable=operation_var, 
                       value="replace").pack(anchor=tk.W, pady=2)
        ttk.Radiobutton(operation_frame, text="Remove tags", variable=operation_var, 
                       value="remove").pack(anchor=tk.W, pady=2)
        ttk.Radiobutton(operation_frame, text="Clear all tags", variable=operation_var, 
                       value="clear").pack(anchor=tk.W, pady=2)
        
        # Tags input
        tags_frame = ttk.LabelFrame(main_frame, text="Tags", padding="10")
        tags_frame.pack(fill=tk.X, pady=10)
        
        ttk.Label(tags_frame, text="Enter tags (comma-separated):").pack(anchor=tk.W)
        tags_var = tk.StringVar()
        tags_entry = ttk.Entry(tags_frame, textvariable=tags_var, width=60)
        tags_entry.pack(fill=tk.X, pady=5)
        
        # Show existing tags summary
        existing_tags = set()
        for item_id in selected_items:
            item = self.library_tree.item(item_id)
            tags = item['values'][4]
            if tags:
                existing_tags.update(tag.strip() for tag in tags.split(',') if tag.strip())
        
        if existing_tags:
            summary_text = f"Current tags in selection: {', '.join(sorted(existing_tags))}"
            ttk.Label(tags_frame, text=summary_text, wraplength=550, 
                     foreground=self.colors['accent']).pack(anchor=tk.W, pady=5)
        
        # Preview frame
        preview_frame = ttk.LabelFrame(main_frame, text="Preview", padding="10")
        preview_frame.pack(fill=tk.BOTH, expand=True, pady=10)
        
        preview_text = tk.Text(preview_frame, height=8, wrap=tk.WORD,
                              bg=self.colors['entry_bg'],
                              fg=self.colors['fg'],
                              insertbackground=self.colors['fg'],
                              highlightthickness=1,
                              highlightbackground=self.colors['border'],
                              highlightcolor=self.colors['accent'])
        preview_scrollbar = ttk.Scrollbar(preview_frame, orient="vertical", 
                                        command=preview_text.yview)
        preview_text.configure(yscrollcommand=preview_scrollbar.set)
        
        preview_text.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        preview_scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        def update_preview(*args):
            """Update preview based on operation and tags"""
            operation = operation_var.get()
            new_tags = [tag.strip() for tag in tags_var.get().split(',') if tag.strip()]
            
            preview_content = []
            for item_id in selected_items:
                item = self.library_tree.item(item_id)
                filename = item['values'][0]
                current_tags = [tag.strip() for tag in item['values'][4].split(',') if tag.strip()] if item['values'][4] else []
                
                if operation == "add":
                    final_tags = current_tags + [tag for tag in new_tags if tag not in current_tags]
                elif operation == "replace":
                    final_tags = new_tags
                elif operation == "remove":
                    final_tags = [tag for tag in current_tags if tag not in new_tags]
                elif operation == "clear":
                    final_tags = []
                else:
                    final_tags = current_tags
                
                preview_content.append(f"{filename}: {', '.join(final_tags) if final_tags else '(no tags)'}")
            
            preview_text.delete('1.0', tk.END)
            preview_text.insert('1.0', '\n'.join(preview_content))
        
        # Bind preview update
        operation_var.trace('w', update_preview)
        tags_var.trace('w', update_preview)
        
        # Initial preview
        update_preview()
        
        # Button frame
        button_frame = ttk.Frame(dialog)
        button_frame.pack(side="bottom", fill="x", pady=15)
        
        def apply_bulk_tags():
            """Apply bulk tag changes"""
            operation = operation_var.get()
            new_tags = [tag.strip() for tag in tags_var.get().split(',') if tag.strip()]
            
            updated = 0
            errors = []
            
            for item_id in selected_items:
                try:
                    item = self.library_tree.item(item_id)
                    song_id = item['text']
                    current_tags = [tag.strip() for tag in item['values'][4].split(',') if tag.strip()] if item['values'][4] else []
                    
                    if operation == "add":
                        final_tags = current_tags + [tag for tag in new_tags if tag not in current_tags]
                    elif operation == "replace":
                        final_tags = new_tags
                    elif operation == "remove":
                        final_tags = [tag for tag in current_tags if tag not in new_tags]
                    elif operation == "clear":
                        final_tags = []
                    else:
                        final_tags = current_tags
                    
                    # Update database
                    final_tags_str = ', '.join(final_tags) if final_tags else ''
                    self.cursor.execute("UPDATE songs SET tags = ? WHERE id = ?", 
                                       (final_tags_str, song_id))
                    updated += 1
                    
                except Exception as e:
                    errors.append(f"Error updating {item['values'][0]}: {str(e)}")
            
            if updated > 0:
                self.conn.commit()
                self.update_library_list()
            
            # Show result
            if errors:
                msg = f"Updated {updated} songs with {len(errors)} errors:\n\n" + '\n'.join(errors[:5])
                if len(errors) > 5:
                    msg += f"\n... and {len(errors) - 5} more errors"
                messagebox.showwarning("Partial Success", msg)
            else:
                messagebox.showinfo("Success", f"Successfully updated tags for {updated} songs")
            
            dialog.destroy()
        
        # Center buttons
        button_container = ttk.Frame(button_frame)
        button_container.pack()
        
        ttk.Button(button_container, text="Apply", command=apply_bulk_tags, 
                  style='Accent.TButton', width=15).pack(side=tk.LEFT, padx=5)
        ttk.Button(button_container, text="Cancel", command=dialog.destroy, 
                  width=15).pack(side=tk.LEFT, padx=5)
        
        # Focus on tags entry
        tags_entry.focus_set()
        
        # Bind Enter key to apply
        dialog.bind('<Return>', lambda e: apply_bulk_tags())
        dialog.bind('<Escape>', lambda e: dialog.destroy())
    
    def __del__(self):
        """Clean up database connection"""
        if hasattr(self, 'conn') and self.conn:
            self.conn.close()
#~

#@m Main Method
#|
#|The application's main entry point.
def main():
    root = tk.Tk()
    app = MusicPlaylistManager(root)
    root.mainloop()
#~

if __name__ == "__main__":
    main()


#[/About]
#|   This is another
#|   test article.
#~
