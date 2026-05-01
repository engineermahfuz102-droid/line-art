"""
Unit tests for utility functions.
Run with: pytest test_utils.py -v
"""
import pytest
from unittest.mock import patch, MagicMock
import utils
import config


class TestSVGExtraction:
    """Tests for SVG extraction functionality."""
    
    def test_extract_valid_svg(self):
        """Test extraction of valid SVG code."""
        text = '<svg width="100" height="100"><circle cx="50" cy="50" r="40"/></svg>'
        result = utils.extract_svg(text)
        assert result is not None
        assert result.startswith('<svg')
        assert result.endswith('</svg>')
    
    def test_extract_svg_with_markdown(self):
        """Test extraction from markdown code blocks."""
        text = '```svg\n<svg><rect/></svg>\n```'
        result = utils.extract_svg(text)
        assert result is not None
        assert '<svg>' in result
    
    def test_extract_svg_with_text_before_after(self):
        """Test extraction with surrounding text."""
        text = 'Here is your SVG: <svg><circle/></svg> Hope you like it!'
        result = utils.extract_svg(text)
        assert result is not None
        assert result == '<svg><circle/></svg>'
    
    def test_extract_no_svg(self):
        """Test when no SVG is present."""
        text = 'This is just plain text without any SVG'
        result = utils.extract_svg(text)
        assert result is None
    
    def test_extract_incomplete_svg(self):
        """Test extraction adds closing tag if missing."""
        text = '<svg><rect/>'
        result = utils.extract_svg(text)
        assert result is not None
        assert result.endswith('</svg>')


class TestSVGValidation:
    """Tests for SVG validation functionality."""
    
    def test_validate_valid_svg(self):
        """Test validation of valid SVG."""
        svg = '<svg xmlns="http://www.w3.org/2000/svg"><circle cx="50" cy="50" r="40"/></svg>'
        is_valid, error = utils.validate_svg(svg)
        assert is_valid is True
        assert error is None
    
    def test_validate_empty_svg(self):
        """Test validation of empty SVG."""
        is_valid, error = utils.validate_svg('')
        assert is_valid is False
        assert 'Empty' in error
    
    def test_validate_missing_opening_tag(self):
        """Test validation when opening tag is missing."""
        svg = '<circle cx="50" cy="50" r="40"/></svg>'
        is_valid, error = utils.validate_svg(svg)
        assert is_valid is False
        assert 'opening tag' in error
    
    def test_validate_missing_closing_tag(self):
        """Test validation when closing tag is missing."""
        svg = '<svg><circle cx="50" cy="50" r="40"/>'
        is_valid, error = utils.validate_svg(svg)
        assert is_valid is False
        assert 'closing tag' in error
    
    def test_validate_unbalanced_tags(self):
        """Test validation with unbalanced tags."""
        svg = '<svg></svg><svg></svg></svg>'
        is_valid, error = utils.validate_svg(svg)
        assert is_valid is False
        assert 'Unbalanced' in error
    
    def test_validate_dangerous_script(self):
        """Test validation rejects script tags."""
        svg = '<svg><script>alert("xss")</script></svg>'
        is_valid, error = utils.validate_svg(svg)
        assert is_valid is False
        assert 'dangerous' in error.lower()
    
    def test_validate_dangerous_javascript(self):
        """Test validation rejects javascript: URLs."""
        svg = '<svg><a href="javascript:alert(1)">click</a></svg>'
        is_valid, error = utils.validate_svg(svg)
        assert is_valid is False
        assert 'dangerous' in error.lower()
    
    def test_validate_size_limit(self):
        """Test validation enforces size limits."""
        # Create SVG larger than limit
        large_svg = '<svg>' + 'x' * (config.SVG_MAX_SIZE_KB * 1024 + 1000) + '</svg>'
        is_valid, error = utils.validate_svg(large_svg)
        assert is_valid is False
        assert 'too large' in error.lower()


class TestSVGSanitization:
    """Tests for SVG sanitization functionality."""
    
    def test_sanitize_removes_script(self):
        """Test sanitization removes script tags."""
        svg = '<svg><script>alert("xss")</script><circle/></svg>'
        result = utils.sanitize_svg(svg)
        assert '<script' not in result.lower()
        assert '<circle' in result.lower()
    
    def test_sanitize_preserves_valid_tags(self):
        """Test sanitization preserves valid SVG tags."""
        svg = '<svg><circle cx="50" cy="50" r="40"/><rect x="10" y="10"/></svg>'
        result = utils.sanitize_svg(svg)
        assert '<circle' in result
        assert '<rect' in result
    
    def test_sanitize_preserves_animations(self):
        """Test sanitization preserves animation tags."""
        svg = '<svg><circle><animate attributeName="r" from="10" to="50"/></circle></svg>'
        result = utils.sanitize_svg(svg)
        assert '<animate' in result


class TestSVGOptimization:
    """Tests for SVG optimization functionality."""
    
    def test_optimize_removes_whitespace(self):
        """Test optimization removes excessive whitespace."""
        svg = '<svg>  \n  <circle  />  \n  </svg>'
        result = utils.optimize_svg(svg)
        assert '  ' not in result
        assert '\n' not in result
    
    def test_optimize_removes_comments(self):
        """Test optimization removes comments."""
        svg = '<svg><!-- This is a comment --><circle/></svg>'
        result = utils.optimize_svg(svg)
        assert '<!--' not in result
        assert '<circle' in result
    
    def test_optimize_preserves_structure(self):
        """Test optimization preserves SVG structure."""
        svg = '<svg><g><circle/></g></svg>'
        result = utils.optimize_svg(svg)
        assert '<svg>' in result
        assert '<g>' in result
        assert '<circle' in result


class TestCacheKey:
    """Tests for cache key generation."""
    
    def test_generate_cache_key_consistent(self):
        """Test cache key is consistent for same input."""
        key1 = utils.generate_cache_key("bouncing ball", "llama3")
        key2 = utils.generate_cache_key("bouncing ball", "llama3")
        assert key1 == key2
    
    def test_generate_cache_key_different_prompts(self):
        """Test different prompts generate different keys."""
        key1 = utils.generate_cache_key("bouncing ball", "llama3")
        key2 = utils.generate_cache_key("rotating gear", "llama3")
        assert key1 != key2
    
    def test_generate_cache_key_different_models(self):
        """Test different models generate different keys."""
        key1 = utils.generate_cache_key("bouncing ball", "llama3")
        key2 = utils.generate_cache_key("bouncing ball", "mistral")
        assert key1 != key2
    
    def test_generate_cache_key_case_insensitive(self):
        """Test cache key is case insensitive for prompts."""
        key1 = utils.generate_cache_key("Bouncing Ball", "llama3")
        key2 = utils.generate_cache_key("bouncing ball", "llama3")
        assert key1 == key2


class TestErrorFormatting:
    """Tests for error message formatting."""
    
    def test_format_connection_error(self):
        """Test formatting of connection errors."""
        result = utils.format_error_message("connection refused")
        assert '⚠️' in result
        assert 'Ollama' in result
    
    def test_format_timeout_error(self):
        """Test formatting of timeout errors."""
        result = utils.format_error_message("request timeout")
        assert '⏱️' in result
        assert 'timeout' in result.lower()
    
    def test_format_invalid_error(self):
        """Test formatting of invalid SVG errors."""
        result = utils.format_error_message("invalid svg structure")
        assert '❌' in result
        assert 'invalid' in result.lower()
    
    def test_format_generic_error(self):
        """Test formatting of generic errors."""
        result = utils.format_error_message("something went wrong")
        assert '❌' in result
        assert 'something went wrong' in result.lower()


class TestSVGInfo:
    """Tests for SVG information extraction."""
    
    def test_get_svg_info_basic(self):
        """Test basic SVG info extraction."""
        svg = '<svg viewBox="0 0 100 100"><circle/></svg>'
        info = utils.get_svg_info(svg)
        
        assert 'size_bytes' in info
        assert 'size_kb' in info
        assert 'line_count' in info
        assert info['size_bytes'] > 0
    
    def test_get_svg_info_with_animations(self):
        """Test SVG info detects animations."""
        svg = '<svg><circle><animate attributeName="r"/></circle></svg>'
        info = utils.get_svg_info(svg)
        
        assert info['has_animations'] is True
        assert info['animation_count'] >= 1
    
    def test_get_svg_info_no_animations(self):
        """Test SVG info with no animations."""
        svg = '<svg><circle/></svg>'
        info = utils.get_svg_info(svg)
        
        assert info['has_animations'] is False
        assert info['animation_count'] == 0
    
    def test_get_svg_info_viewbox(self):
        """Test SVG info extracts viewBox."""
        svg = '<svg viewBox="0 0 400 300"><rect/></svg>'
        info = utils.get_svg_info(svg)
        
        assert 'viewBox' in info
        assert info['viewBox'] == '0 0 400 300'


class TestOllamaStatus:
    """Tests for Ollama status checking."""
    
    @patch('utils.requests.get')
    def test_check_ollama_running(self, mock_get):
        """Test when Ollama is running."""
        mock_response = MagicMock()
        mock_response.status_code = 200
        mock_get.return_value = mock_response
        
        is_running, message = utils.check_ollama_status()
        assert is_running is True
        assert message is None
    
    @patch('utils.requests.get')
    def test_check_ollama_not_running(self, mock_get):
        """Test when Ollama is not running."""
        mock_get.side_effect = ConnectionError()
        
        is_running, message = utils.check_ollama_status()
        assert is_running is False
        assert message is not None
        assert 'connect' in message.lower()
    
    @patch('utils.requests.get')
    def test_check_ollama_timeout(self, mock_get):
        """Test when Ollama request times out."""
        mock_get.side_effect = TimeoutError()
        
        is_running, message = utils.check_ollama_status()
        assert is_running is False
        assert message is not None


# Run tests
if __name__ == '__main__':
    pytest.main([__file__, '-v'])

# Made with Bob
